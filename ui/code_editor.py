from PyQt6.QtWidgets import QPlainTextEdit, QWidget, QLabel, QMenu, QDialog, QVBoxLayout, QPushButton
from PyQt6.QtGui import QFont, QTextCharFormat, QColor, QPainter, QTextCursor, QAction
from PyQt6.QtCore import Qt, QRect, QSize
import re
from ui.syntax_highlighter import PythonHighlighter

class LineNumberArea(QWidget):
    def __init__(self, editor):
        super().__init__(editor)
        self.editor = editor
        self.setStyleSheet("""
            QWidget {
                background-color: #2d2d2d;
                border-right: 1px solid #3d3d3d;
            }
        """)
        self.show()  # Explicitly show the widget

    def sizeHint(self):
        return QSize(self.editor.line_number_area_width(), 0)

    def paintEvent(self, event):
        self.editor.line_number_area_paint_event(event)

class LintErrorDialog(QDialog):
    def __init__(self, error_message, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Lint Error")
        self.setWindowFlags(Qt.WindowType.Tool | Qt.WindowType.FramelessWindowHint)

        # Create layout
        layout = QVBoxLayout(self)

        # Add error message
        error_label = QLabel(error_message)
        error_label.setWordWrap(True)
        error_label.setStyleSheet("""
            QLabel {
                color: #ff6b6b;
                background-color: #2d2d2d;
                padding: 10px;
                border: 1px solid #3d3d3d;
                border-radius: 5px;
            }
        """)
        layout.addWidget(error_label)

        # Add close button
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.accept)
        close_button.setStyleSheet("""
            QPushButton {
                background-color: #3d3d3d;
                color: white;
                border: none;
                padding: 5px;
                border-radius: 3px;
            }
            QPushButton:hover {
                background-color: #4d4d4d;
            }
        """)
        layout.addWidget(close_button)

        # Set dialog size
        self.setFixedWidth(400)

class CodeEditor(QPlainTextEdit):
    def __init__(self, parent=None, settings_manager=None):
        super().__init__(parent)
        self.settings_manager = settings_manager

        # Set initial font and style
        self.setFont(QFont("Consolas", 12))
        self.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        self.setTabStopDistance(40)  # 4 spaces
        self.setStyleSheet("""
            QPlainTextEdit {
                background-color: #1e1e1e;
                border: none;
                padding: 10px;
            }
        """)

        # Line number area
        self.line_number_area = LineNumberArea(self)
        self.line_number_area.show()  # Explicitly show the line number area
        self.blockCountChanged.connect(self.update_line_number_area_width)
        self.updateRequest.connect(self.update_line_number_area)
        self.update_line_number_area_width(0)

        # Syntax highlighter
        self.highlighter = PythonHighlighter(self.document(), settings_manager)

        # Error highlighting
        self.error_lines = {}  # Dictionary to store error lines and their messages
        self.error_format = QTextCharFormat()
        self.error_format.setBackground(QColor("#4a1f1f"))
        self.error_format.setUnderlineColor(QColor("#ff6b6b"))
        self.error_format.setUnderlineStyle(QTextCharFormat.UnderlineStyle.WaveUnderline)

        # Auto-indentation
        self.textChanged.connect(self.handle_text_change)
        self.last_cursor_position = 0

    def line_number_area_width(self):
        digits = len(str(max(1, self.blockCount())))
        space = 3 + self.fontMetrics().horizontalAdvance('9') * digits
        return max(space, 30)  # Ensure minimum width of 30 pixels

    def update_line_number_area_width(self, _):
        width = self.line_number_area_width()
        self.setViewportMargins(width, 0, 0, 0)

    def update_line_number_area(self, rect, dy):
        if dy:
            self.line_number_area.scroll(0, dy)
        else:
            self.line_number_area.update(0, rect.y(), self.line_number_area.width(), rect.height())
        if rect.contains(self.viewport().rect()):
            self.update_line_number_area_width(0)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        cr = self.contentsRect()
        width = self.line_number_area_width()
        self.line_number_area.setGeometry(QRect(cr.left(), cr.top(), width, cr.height()))

    def line_number_area_paint_event(self, event):
        painter = QPainter(self.line_number_area)
        painter.fillRect(event.rect(), QColor("#2d2d2d"))

        # Use the same font as the editor
        painter.setFont(self.font())

        block = self.firstVisibleBlock()
        block_number = block.blockNumber()
        offset = self.contentOffset()
        top = self.blockBoundingGeometry(block).translated(offset).top()
        bottom = top + self.blockBoundingRect(block).height()

        while block.isValid() and top <= event.rect().bottom():
            if block.isVisible() and bottom >= event.rect().top():
                number = str(block_number + 1)

                # Check if this line has an error
                if block_number in self.error_lines:
                    # Use red color for line numbers with errors
                    painter.setPen(QColor("#ff6b6b"))
                else:
                    # Use normal color for other line numbers
                    painter.setPen(QColor("#d4d4d4"))

                painter.drawText(0, int(top), self.line_number_area.width() - 5, self.fontMetrics().height(),
                               Qt.AlignmentFlag.AlignRight, number)

            block = block.next()
            top = bottom
            bottom = top + self.blockBoundingRect(block).height()
            block_number += 1

    def highlight_error_line(self, line_number, error_message):
        """Highlight a specific line with an error message."""
        # Convert line number to block number (0-based)
        block_number = line_number - 1

        # Store the error message
        self.error_lines[block_number] = error_message

        # Get the block
        block = self.document().findBlockByNumber(block_number)
        if block.isValid():
            # Create a cursor for the block
            cursor = QTextCursor(block)
            cursor.select(QTextCursor.SelectionType.LineUnderCursor)

            # Apply the error format
            cursor.mergeCharFormat(self.error_format)

            # Update the line number area
            self.line_number_area.update()

    def clear_error_highlights(self):
        """Clear only this editor's error highlights, without disturbing
        other formatting applied elsewhere (e.g. search highlights)."""
        # Clear formatting only on the specific lines that had error highlights
        for block_number in self.error_lines:
            block = self.document().findBlockByNumber(block_number)
            if block.isValid():
                cursor = QTextCursor(block)
                cursor.select(QTextCursor.SelectionType.LineUnderCursor)
                cursor.setCharFormat(QTextCharFormat())

        # Clear the error lines dictionary
        self.error_lines.clear()

        # Update the line number area
        self.line_number_area.update()

        # Update the line number area
        self.line_number_area.update()

    def mouseMoveEvent(self, event):
        """Show error message in status bar when hovering over error lines."""
        # Get the cursor position
        cursor = self.cursorForPosition(event.pos())
        block_number = cursor.blockNumber()

        # Check if this line has an error
        if block_number in self.error_lines:
            # Get the main window's status bar
            main_window = self.window()
            if main_window and hasattr(main_window, 'status_bar'):
                # Show the error message with a temporary duration
                main_window.status_bar.showMessage(self.error_lines[block_number], 0)  # 0 means show until next message
                # Force the status bar to update immediately
                main_window.status_bar.repaint()
        else:
            # Clear the status bar if no error
            main_window = self.window()
            if main_window and hasattr(main_window, 'status_bar'):
                main_window.status_bar.clearMessage()
                main_window.status_bar.repaint()

        super().mouseMoveEvent(event)

    def leaveEvent(self, event):
        """Clear status bar when mouse leaves the editor."""
        main_window = self.window()
        if main_window and hasattr(main_window, 'status_bar'):
            main_window.status_bar.clearMessage()
            main_window.status_bar.repaint()
        super().leaveEvent(event)

    def get_indentation_level(self, text):
        """Calculate the indentation level of a line of text."""
        return len(text) - len(text.lstrip())

    def strip_strings_and_comments(self, text):
        """Strip string literals and comments so keyword patterns below don't
        false-match on code-like text that's actually inside a string, e.g.
        msg = "if you want: return"."""
        text = re.sub(r'"[^"\\]*(?:\\.[^"\\]*)*"', '""', text)
        text = re.sub(r"'[^'\\]*(?:\\.[^'\\]*)*'", "''", text)
        return text.split('#')[0].strip()

    def should_increase_indent(self, text):
        """Check if the current line should increase indentation for the next line."""
        # Remove strings and comments
        text = self.strip_strings_and_comments(text)
        if not text:
            return False

        # Check for statements that should increase indentation
        increase_patterns = [
            r':\s*$',  # Ends with colon
            r'def\s+\w+\s*\(',  # Function definition
            r'class\s+\w+\s*\(?',  # Class definition
            r'if\s+.+:',  # If statement
            r'elif\s+.+:',  # Elif statement
            r'else\s*:',  # Else statement
            r'for\s+.+:',  # For loop
            r'while\s+.+:',  # While loop
            r'try\s*:',  # Try block
            r'except\s+.+:',  # Except block
            r'finally\s*:',  # Finally block
            r'with\s+.+:'  # With statement
        ]

        for pattern in increase_patterns:
            if re.search(pattern, text):
                return True
        return False

    def should_decrease_indent(self, text):
        """Check if the current line should decrease indentation for the next line."""
        # Remove strings and comments
        text = self.strip_strings_and_comments(text)
        if not text:
            return False

        # Check for statements that should decrease indentation
        decrease_patterns = [
            r'^\s*(return|break|continue|pass)\s*$',  # Control flow statements
            r'^\s*raise\s+.+$',  # Raise statement
            r'^\s*return\s+.+$'  # Return with value
        ]

        for pattern in decrease_patterns:
            if re.search(pattern, text):
                return True
        return False

    def handle_text_change(self):
        """Handle text changes and implement auto-indentation."""
        cursor = self.textCursor()
        current_position = cursor.position()

        # Check if we just added a new line (Enter/Return was pressed)
        if current_position > self.last_cursor_position and self.toPlainText()[current_position-1] == '\n':
            # Get the current block (line)
            current_block = cursor.block()
            previous_block = current_block.previous()

            if previous_block.isValid():
                # Get the text of the previous line
                previous_text = previous_block.text()

                # Calculate base indentation
                base_indent = self.get_indentation_level(previous_text)

                # Check if we should increase or decrease indentation
                if self.should_increase_indent(previous_text):
                    base_indent += 4  # Increase by one level (4 spaces)
                elif self.should_decrease_indent(previous_text):
                    base_indent = max(0, base_indent - 4)  # Decrease by one level

                # Apply the indentation
                cursor.insertText(' ' * base_indent)

        # Update the last cursor position
        self.last_cursor_position = current_position

    def keyPressEvent(self, event):
        """Handle key press events, specifically Tab and Shift+Tab for indentation."""
        # Handle Tab key for indentation
        if event.key() == Qt.Key.Key_Tab:
            # Check if Shift modifier is pressed
            if event.modifiers() & Qt.KeyboardModifier.ShiftModifier:
                # Shift+Tab for dedent
                self.dedent_text()
            else:
                # Tab for indent
                self.indent_text()
            return  # Don't call super() to prevent default Tab behavior

        # Handle Shift+Tab as Backtab (some systems send this instead)
        elif event.key() == Qt.Key.Key_Backtab:
            self.dedent_text()
            return

        # For all other keys, use default behavior
        super().keyPressEvent(event)

    def indent_text(self):
        """Indent selected text or current line by 4 spaces."""
        cursor = self.textCursor()

        if cursor.hasSelection():
            # Indent selected lines
            self.indent_selected_lines(cursor)
        else:
            # Insert 4 spaces at cursor position
            cursor.insertText("    ")

    def dedent_text(self):
        """Dedent selected text or current line by 4 spaces."""
        cursor = self.textCursor()

        if cursor.hasSelection():
            # Dedent selected lines
            self.dedent_selected_lines(cursor)
        else:
            # Remove up to 4 spaces before cursor
            self.dedent_current_line(cursor)

    def indent_selected_lines(self, cursor):
        """Indent all lines in the selection."""
        # Get selection boundaries
        start = cursor.selectionStart()
        end = cursor.selectionEnd()

        # Move to start and get block
        cursor.setPosition(start)
        start_block = cursor.blockNumber()

        # Move to end and get block
        cursor.setPosition(end)
        end_block = cursor.blockNumber()

        # Begin edit block for undo
        cursor.beginEditBlock()

        # Process each line
        for block_num in range(start_block, end_block + 1):
            # Move to start of line
            cursor.movePosition(QTextCursor.MoveOperation.Start)
            for _ in range(block_num):
                cursor.movePosition(QTextCursor.MoveOperation.Down)

            # Insert 4 spaces at beginning of line
            cursor.insertText("    ")

        cursor.endEditBlock()

    def dedent_selected_lines(self, cursor):
        """Dedent all lines in the selection."""
        # Get selection boundaries
        start = cursor.selectionStart()
        end = cursor.selectionEnd()

        # Move to start and get block
        cursor.setPosition(start)
        start_block = cursor.blockNumber()

        # Move to end and get block
        cursor.setPosition(end)
        end_block = cursor.blockNumber()

        # Begin edit block for undo
        cursor.beginEditBlock()

        # Process each line
        for block_num in range(start_block, end_block + 1):
            # Move to start of line
            cursor.movePosition(QTextCursor.MoveOperation.Start)
            for _ in range(block_num):
                cursor.movePosition(QTextCursor.MoveOperation.Down)

            # Get line text and check for leading spaces
            line_text = cursor.block().text()
            spaces_to_remove = min(4, len(line_text) - len(line_text.lstrip(' ')))

            if spaces_to_remove > 0:
                # Select the spaces to remove
                cursor.movePosition(QTextCursor.MoveOperation.Right,
                                  QTextCursor.MoveMode.KeepAnchor,
                                  spaces_to_remove)
                # Remove them
                cursor.removeSelectedText()

        cursor.endEditBlock()

    def dedent_current_line(self, cursor):
        """Dedent the current line by removing up to 4 spaces."""
        # Move to start of line
        cursor.movePosition(QTextCursor.MoveOperation.StartOfLine)

        # Get line text and check for leading spaces
        line_text = cursor.block().text()
        spaces_to_remove = min(4, len(line_text) - len(line_text.lstrip(' ')))

        if spaces_to_remove > 0:
            # Select the spaces to remove
            cursor.movePosition(QTextCursor.MoveOperation.Right,
                              QTextCursor.MoveMode.KeepAnchor,
                              spaces_to_remove)
            # Remove them
            cursor.removeSelectedText()

    def update_highlighting(self):
        """Update syntax highlighting based on current settings."""
        if self.highlighter:
            self.highlighter.update_highlighting_rules()
            self.highlighter.rehighlight()

    def contextMenuEvent(self, event):
        """Show context menu with editing options."""
        # Get the cursor position
        cursor = self.cursorForPosition(event.pos())
        block_number = cursor.blockNumber()

        # Create context menu
        menu = QMenu(self)

        # Add standard editing actions
        undo_action = QAction("Undo", self)
        undo_action.setShortcut("Ctrl+Z")
        undo_action.triggered.connect(self.undo)
        undo_action.setEnabled(self.document().isUndoAvailable())
        menu.addAction(undo_action)

        redo_action = QAction("Redo", self)
        redo_action.setShortcut("Ctrl+Y")
        redo_action.triggered.connect(self.redo)
        redo_action.setEnabled(self.document().isRedoAvailable())
        menu.addAction(redo_action)

        menu.addSeparator()

        cut_action = QAction("Cut", self)
        cut_action.setShortcut("Ctrl+X")
        cut_action.triggered.connect(self.cut)
        cut_action.setEnabled(self.textCursor().hasSelection())
        menu.addAction(cut_action)

        copy_action = QAction("Copy", self)
        copy_action.setShortcut("Ctrl+C")
        copy_action.triggered.connect(self.copy)
        copy_action.setEnabled(self.textCursor().hasSelection())
        menu.addAction(copy_action)

        paste_action = QAction("Paste", self)
        paste_action.setShortcut("Ctrl+V")
        paste_action.triggered.connect(self.paste)
        menu.addAction(paste_action)

        menu.addSeparator()

        select_all_action = QAction("Select All", self)
        select_all_action.setShortcut("Ctrl+A")
        select_all_action.triggered.connect(self.selectAll)
        menu.addAction(select_all_action)

        menu.addSeparator()

        # Add indent/dedent actions
        indent_action = QAction("Indent", self)
        indent_action.setShortcut("Tab")
        indent_action.triggered.connect(self.indent_text)
        menu.addAction(indent_action)

        dedent_action = QAction("Dedent", self)
        dedent_action.setShortcut("Shift+Tab")
        dedent_action.triggered.connect(self.dedent_text)
        menu.addAction(dedent_action)

        # Check if this line has an error and add error info if present
        if block_number in self.error_lines:
            menu.addSeparator()
            error_action = QAction(f"Error: {self.error_lines[block_number]}", self)
            error_action.setEnabled(False)  # Make it non-clickable, just informational
            menu.addAction(error_action)

            show_error_action = QAction("Show Error Details", self)
            show_error_action.triggered.connect(lambda: self.show_error_dialog(self.error_lines[block_number]))
            menu.addAction(show_error_action)

        # Show the menu
        menu.exec(event.globalPos())

    def show_error_dialog(self, error_message):
        """Show error dialog with detailed error information."""
        dialog = LintErrorDialog(error_message, self)
        dialog.exec()