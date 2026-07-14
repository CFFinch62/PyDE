from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLineEdit,
                            QPushButton, QCheckBox, QLabel, QMessageBox)
from PyQt6.QtCore import pyqtSignal, QRegularExpression
from PyQt6.QtGui import QTextCursor, QTextCharFormat, QColor, QKeySequence, QShortcut, QTextDocument


class SearchWidget(QWidget):
    """A reusable search and replace widget for text editors."""

    # Signals
    searchRequested = pyqtSignal(str, dict)  # search_text, options
    replaceRequested = pyqtSignal(str, str, dict)  # search_text, replace_text, options
    closed = pyqtSignal()

    def __init__(self, parent=None, show_replace=False):
        super().__init__(parent)
        self.target_editor = None
        self.current_matches = []
        self.current_match_index = -1
        self.search_format = QTextCharFormat()
        self.search_format.setBackground(QColor("#FFD700"))  # Gold background
        self.search_format.setForeground(QColor("#000000"))  # Black text

        self.setup_ui(show_replace)
        self.setup_shortcuts()

    def setup_ui(self, show_replace):
        """Set up the user interface."""
        self.setStyleSheet("""
            QWidget {
                background-color: #2d2d2d;
                color: #ffffff;
                border: 1px solid #3d3d3d;
            }
            QLineEdit {
                background-color: #1e1e1e;
                border: 1px solid #3d3d3d;
                padding: 5px;
                border-radius: 3px;
            }
            QPushButton {
                background-color: #3d3d3d;
                border: 1px solid #4d4d4d;
                padding: 5px 10px;
                border-radius: 3px;
            }
            QPushButton:hover {
                background-color: #4d4d4d;
            }
            QPushButton:pressed {
                background-color: #2d2d2d;
            }
            QCheckBox {
                spacing: 5px;
            }
            QCheckBox::indicator {
                width: 13px;
                height: 13px;
            }
            QCheckBox::indicator:unchecked {
                background-color: #1e1e1e;
                border: 1px solid #3d3d3d;
            }
            QCheckBox::indicator:checked {
                background-color: #0078d7;
                border: 1px solid #0078d7;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 5, 10, 5)
        layout.setSpacing(5)

        # Search row
        search_row = QHBoxLayout()
        search_row.addWidget(QLabel("Find:"))

        self.search_field = QLineEdit()
        self.search_field.setPlaceholderText("Enter search text...")
        self.search_field.textChanged.connect(self.on_search_text_changed)
        self.search_field.returnPressed.connect(self.find_next)
        search_row.addWidget(self.search_field)

        self.find_next_btn = QPushButton("Next")
        self.find_next_btn.clicked.connect(self.find_next)
        search_row.addWidget(self.find_next_btn)

        self.find_prev_btn = QPushButton("Previous")
        self.find_prev_btn.clicked.connect(self.find_previous)
        search_row.addWidget(self.find_prev_btn)

        self.close_btn = QPushButton("×")
        self.close_btn.setFixedSize(25, 25)
        self.close_btn.clicked.connect(self.close_search)
        search_row.addWidget(self.close_btn)

        layout.addLayout(search_row)

        # Replace row (optional)
        if show_replace:
            replace_row = QHBoxLayout()
            replace_row.addWidget(QLabel("Replace:"))

            self.replace_field = QLineEdit()
            self.replace_field.setPlaceholderText("Enter replacement text...")
            replace_row.addWidget(self.replace_field)

            self.replace_btn = QPushButton("Replace")
            self.replace_btn.clicked.connect(self.replace_current)
            replace_row.addWidget(self.replace_btn)

            self.replace_all_btn = QPushButton("Replace All")
            self.replace_all_btn.clicked.connect(self.replace_all)
            replace_row.addWidget(self.replace_all_btn)

            # Add spacer to align with close button
            replace_row.addWidget(QWidget())

            layout.addLayout(replace_row)
        else:
            self.replace_field = None
            self.replace_btn = None
            self.replace_all_btn = None

        # Options row
        options_row = QHBoxLayout()

        self.case_sensitive_cb = QCheckBox("Case sensitive")
        options_row.addWidget(self.case_sensitive_cb)

        self.whole_word_cb = QCheckBox("Whole word")
        options_row.addWidget(self.whole_word_cb)

        self.regex_cb = QCheckBox("Regular expression")
        options_row.addWidget(self.regex_cb)

        # Match counter
        self.match_label = QLabel("No matches")
        self.match_label.setStyleSheet("color: #888888;")
        options_row.addStretch()
        options_row.addWidget(self.match_label)

        layout.addLayout(options_row)

        # Connect option changes to search update
        self.case_sensitive_cb.toggled.connect(self.on_search_text_changed)
        self.whole_word_cb.toggled.connect(self.on_search_text_changed)
        self.regex_cb.toggled.connect(self.on_search_text_changed)

    def setup_shortcuts(self):
        """Set up keyboard shortcuts."""
        # Escape to close
        escape_shortcut = QShortcut(QKeySequence("Escape"), self)
        escape_shortcut.activated.connect(self.close_search)

        # F3 for find next
        f3_shortcut = QShortcut(QKeySequence("F3"), self)
        f3_shortcut.activated.connect(self.find_next)

        # Shift+F3 for find previous
        shift_f3_shortcut = QShortcut(QKeySequence("Shift+F3"), self)
        shift_f3_shortcut.activated.connect(self.find_previous)

    def set_target_editor(self, editor):
        """Set the target editor for search operations."""
        self.target_editor = editor

    def get_search_options(self):
        """Get current search options."""
        return {
            'case_sensitive': self.case_sensitive_cb.isChecked(),
            'whole_word': self.whole_word_cb.isChecked(),
            'regex': self.regex_cb.isChecked()
        }

    def on_search_text_changed(self):
        """Handle search text changes."""
        if not self.target_editor:
            return

        search_text = self.search_field.text()
        if not search_text:
            self.clear_highlights()
            self.match_label.setText("No matches")
            return

        self.perform_search(search_text)

    def perform_search(self, search_text):
        """Perform the search and highlight matches."""
        if not self.target_editor:
            return

        self.clear_highlights()
        self.current_matches = []
        self.current_match_index = -1

        options = self.get_search_options()

        # Create search flags using QTextDocument.FindFlag
        flags = QTextDocument.FindFlag(0)
        if options['case_sensitive']:
            flags |= QTextDocument.FindFlag.FindCaseSensitively
        if options['whole_word']:
            flags |= QTextDocument.FindFlag.FindWholeWords

        # Perform search
        cursor = QTextCursor(self.target_editor.document())

        if options['regex']:
            # Use regular expression search
            try:
                regex = QRegularExpression(search_text)
                if not options['case_sensitive']:
                    regex.setPatternOptions(QRegularExpression.PatternOption.CaseInsensitiveOption)

                while True:
                    cursor = self.target_editor.document().find(regex, cursor, flags)
                    if cursor.isNull():
                        break
                    # Create a copy of the cursor to store
                    match_cursor = QTextCursor(cursor)
                    self.current_matches.append(match_cursor)
                    cursor.mergeCharFormat(self.search_format)
            except Exception:
                self.match_label.setText("Invalid regex")
                return
        else:
            # Use plain text search
            while True:
                cursor = self.target_editor.document().find(search_text, cursor, flags)
                if cursor.isNull():
                    break
                # Create a copy of the cursor to store
                match_cursor = QTextCursor(cursor)
                self.current_matches.append(match_cursor)
                cursor.mergeCharFormat(self.search_format)

        # Update match counter
        match_count = len(self.current_matches)
        if match_count == 0:
            self.match_label.setText("No matches")
        else:
            self.match_label.setText(f"{match_count} matches")

    def clear_highlights(self):
        """Clear only this widget's search highlights, without disturbing
        other formatting applied elsewhere (e.g. the editor's error highlights)."""
        if not self.target_editor:
            return

        for match_cursor in self.current_matches:
            clear_cursor = QTextCursor(match_cursor)
            clear_cursor.setCharFormat(QTextCharFormat())

    def find_next(self):
        """Find the next match."""
        if not self.current_matches:
            return

        self.current_match_index = (self.current_match_index + 1) % len(self.current_matches)
        self.select_current_match()

    def find_previous(self):
        """Find the previous match."""
        if not self.current_matches:
            return

        self.current_match_index = (self.current_match_index - 1) % len(self.current_matches)
        self.select_current_match()

    def select_current_match(self):
        """Select the current match in the editor."""
        if not self.current_matches or self.current_match_index < 0:
            return

        cursor = self.current_matches[self.current_match_index]
        self.target_editor.setTextCursor(cursor)
        self.target_editor.ensureCursorVisible()

        # Update match counter
        self.match_label.setText(f"{self.current_match_index + 1} of {len(self.current_matches)}")

    def replace_current(self):
        """Replace the current match."""
        if not self.replace_field or not self.current_matches or self.current_match_index < 0:
            return

        cursor = self.current_matches[self.current_match_index]
        replace_text = self.replace_field.text()

        # Replace the text
        cursor.insertText(replace_text)

        # Refresh search to update matches
        self.on_search_text_changed()

    def replace_all(self):
        """Replace all matches."""
        if not self.replace_field or not self.current_matches:
            return

        replace_text = self.replace_field.text()
        count = len(self.current_matches)

        # Replace from last to first to maintain cursor positions
        for cursor in reversed(self.current_matches):
            cursor.insertText(replace_text)

        # Refresh search
        self.on_search_text_changed()

        QMessageBox.information(self, "Replace All", f"Replaced {count} occurrences.")

    def close_search(self):
        """Close the search widget."""
        self.clear_highlights()
        self.hide()
        self.closed.emit()

    def show_and_focus(self):
        """Show the widget and focus on the search field."""
        self.show()
        self.search_field.setFocus()
        self.search_field.selectAll()
