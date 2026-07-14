from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTextEdit,
                            QPushButton, QLabel,
                            QSplitter, QLineEdit, QCheckBox, QFileDialog,
                            QMenu)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QTextCursor, QColor, QTextCharFormat
from datetime import datetime
import html

class DebugWidget(QWidget):
    """
    A widget that provides debug output functionality with level filtering,
    styling, search, variable inspection, and timing markers.
    """

    # Signal emitted when a debug command is executed
    debugCommandExecuted = pyqtSignal(str, str)  # command, result

    def __init__(self, parent=None, settings_manager=None):
        super().__init__(parent)
        # Set dark background for the entire widget
        self.setStyleSheet("background-color: #1A1A1A;")

        # Store settings manager reference
        self.settings_manager = settings_manager

        # Initialize variable tracking
        self.variable_values = {}
        self.current_file = None

        # Setup UI
        self.setup_ui()

    def setup_ui(self):
        """Set up the UI components."""
        # Main layout
        main_layout = QVBoxLayout(self)

        # Top control section
        control_layout = QHBoxLayout()

        # Debug enabled checkbox
        self.debug_enabled_checkbox = QCheckBox("Enable Debug")
        self.debug_enabled_checkbox.setChecked(True)
        self.debug_enabled_checkbox.setStyleSheet("color: #FFFFFF;")
        control_layout.addWidget(self.debug_enabled_checkbox)

        # Clear button
        self.clear_button = self._create_styled_button("Clear")
        self.clear_button.setToolTip("Clear debug output")
        self.clear_button.clicked.connect(self.clear_debug_output)
        control_layout.addWidget(self.clear_button)

        # Save button
        self.save_button = self._create_styled_button("Save")
        self.save_button.setToolTip("Save debug output to file")
        self.save_button.clicked.connect(self.save_debug_output)
        control_layout.addWidget(self.save_button)

        # Add spacer to push search to the right
        control_layout.addStretch()

        # Search field
        self.search_label = QLabel("Search:")
        self.search_label.setStyleSheet("color: #FFFFFF;")
        self.search_field = QLineEdit()
        self.search_field.setPlaceholderText("Search in debug output...")
        self.search_field.setStyleSheet("""
            QLineEdit {
                background-color: #333333;
                color: #FFFFFF;
                border: 1px solid #555555;
                padding: 5px;
            }
        """)
        self.search_field.textChanged.connect(self.search_debug_output)
        self.search_field.setFixedWidth(200)
        control_layout.addWidget(self.search_label)
        control_layout.addWidget(self.search_field)

        main_layout.addLayout(control_layout)

        # Debug level filters
        debug_filters = QHBoxLayout()
        debug_filters.addWidget(QLabel("Show levels:"))

        # Create checkboxes for each debug level
        self.debug_level_checkboxes = {}
        for level, color in [
            ("debug", "#FFFFFF"),     # Regular debug - White
            ("important", "#FFAA55"), # Important - Orange
            ("info", "#55FFAA"),      # Info - Light green
            ("error", "#FF5555"),     # Error - Red
            ("detail", "#AAAAAA"),    # Detail - Gray
            ("trace", "#00AAFF")      # Trace - Blue
        ]:
            checkbox = QCheckBox(level.capitalize())
            checkbox.setChecked(True)
            # Set a bit of colored styling to help identify the levels
            checkbox.setStyleSheet(f"QCheckBox {{ color: {color}; }}")
            self.debug_level_checkboxes[level] = checkbox
            debug_filters.addWidget(checkbox)

        # Timestamp toggle
        self.show_timestamp_checkbox = QCheckBox("Show Timestamps")
        self.show_timestamp_checkbox.setChecked(True)
        self.show_timestamp_checkbox.setStyleSheet("color: #FFFFFF;")
        debug_filters.addWidget(self.show_timestamp_checkbox)

        main_layout.addLayout(debug_filters)

        # Create splitter for debug views
        splitter = QSplitter(Qt.Orientation.Vertical)
        splitter.setChildrenCollapsible(False)

        # Debug output text area
        self.debug_console = QTextEdit()
        self.debug_console.setReadOnly(True)
        self.debug_console.setFont(QFont("Consolas", 11))
        self.debug_console.setStyleSheet("""
            QTextEdit {
                background-color: #000000;
                color: #FFFFFF;
                border: none;
                padding: 10px;
                font-family: 'Courier New';
                font-size: 10pt;
            }
        """)

        # Setup context menu for debug output
        self.debug_console.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.debug_console.customContextMenuRequested.connect(self.show_debug_context_menu)

        splitter.addWidget(self.debug_console)

        # Variable inspector
        self.variable_inspector = QTextEdit()
        self.variable_inspector.setReadOnly(True)
        self.variable_inspector.setFont(QFont("Consolas", 11))
        self.variable_inspector.setStyleSheet("""
            QTextEdit {
                background-color: #000000;
                color: #FFFFFF;
                border: none;
                padding: 10px;
                font-family: 'Courier New';
                font-size: 10pt;
            }
        """)
        self.variable_inspector.setMaximumHeight(150)
        self.variable_inspector.setHtml("<span style='color:#55AAFF;'>Variable Inspector</span><br>No variables tracked yet")

        # Setup context menu for variable inspector
        self.variable_inspector.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.variable_inspector.customContextMenuRequested.connect(self.show_variable_context_menu)

        splitter.addWidget(self.variable_inspector)

        # Command input
        command_layout = QHBoxLayout()
        self.command_input = QLineEdit()
        self.command_input.setStyleSheet("""
            QLineEdit {
                background-color: #000000;
                color: #FFFFFF;
                border: 1px solid #555555;
                padding: 5px;
                font-family: 'Courier New';
                font-size: 10pt;
            }
        """)
        self.command_input.setPlaceholderText("Enter debug command...")
        self.execute_button = self._create_styled_button("Execute")
        self.execute_button.clicked.connect(self.execute_command)
        self.command_input.returnPressed.connect(self.execute_command)

        command_layout.addWidget(self.command_input)
        command_layout.addWidget(self.execute_button)

        # Add splitter and command input to main layout
        main_layout.addWidget(splitter, 1)  # Give splitter a stretch factor
        main_layout.addLayout(command_layout)

        # Set initial splitter sizes (80% debug console, 20% variable inspector)
        splitter.setSizes([800, 200])

        # Apply default font
        self.apply_default_styling()

        # Setup keyboard shortcuts
        self.setup_shortcuts()

    def _create_styled_button(self, text):
        """Create a button with the debug theme styling."""
        button = QPushButton(text)
        button.setStyleSheet("""
            QPushButton {
                background-color: #333333;
                color: #FFFFFF;
                border: 1px solid #555555;
                padding: 5px 10px;
            }
            QPushButton:hover {
                background-color: #444444;
            }
            QPushButton:pressed {
                background-color: #222222;
            }
            QPushButton:disabled {
                background-color: #2A2A2A;
                color: #777777;
            }
        """)
        return button

    def setup_shortcuts(self):
        """Setup keyboard shortcuts for the debug widget."""
        # We'll implement this later if needed
        pass

    def show_debug_context_menu(self, position):
        """Show context menu for debug output."""
        menu = QMenu()

        # Add actions
        copy_action = menu.addAction("Copy")
        copy_action.triggered.connect(self.copy_debug_selection)

        clear_action = menu.addAction("Clear")
        clear_action.triggered.connect(self.clear_debug_output)

        save_action = menu.addAction("Save to File")
        save_action.triggered.connect(self.save_debug_output)

        # Show the menu
        menu.exec(self.debug_console.mapToGlobal(position))

    def show_variable_context_menu(self, position):
        """Show context menu for variable inspector."""
        menu = QMenu()

        # Add actions
        copy_action = menu.addAction("Copy")
        copy_action.triggered.connect(self.copy_variable_selection)

        clear_action = menu.addAction("Clear")
        clear_action.triggered.connect(self.clear_variables)

        # Show the menu
        menu.exec(self.variable_inspector.mapToGlobal(position))

    def copy_debug_selection(self):
        """Copy selected text from debug output."""
        self.debug_console.copy()

    def copy_variable_selection(self):
        """Copy selected text from variable inspector."""
        self.variable_inspector.copy()

    def clear_debug_output(self):
        """Clear the debug output."""
        self.debug_console.clear()

    def clear_variables(self):
        """Clear the variable inspector."""
        self.variable_values = {}
        self.variable_inspector.setHtml("<span style='color:#55AAFF;'>Variable Inspector</span><br>No variables tracked yet")

    def save_debug_output(self):
        """Save debug output to a file."""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Debug Output", "", "Text Files (*.txt);;All Files (*)"
        )

        if file_path:
            try:
                with open(file_path, 'w') as f:
                    f.write(self.debug_console.toPlainText())
                self.log_debug("Debug output saved to " + file_path, "info")
            except Exception as e:
                self.log_debug(f"Error saving debug output: {str(e)}", "error")

    def search_debug_output(self):
        """Search in debug output."""
        search_text = self.search_field.text()
        if not search_text:
            return

        # Reset any previous search formatting
        cursor = self.debug_console.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.Start)
        self.debug_console.setTextCursor(cursor)

        # Find and highlight matches
        found = self.debug_console.find(search_text)
        if found:
            # Highlight the found text
            format = QTextCharFormat()
            format.setBackground(QColor("#553300"))  # Dark orange background
            format.setForeground(QColor("#FFFFFF"))  # White text

            cursor = self.debug_console.textCursor()
            cursor.mergeCharFormat(format)
            self.debug_console.setTextCursor(cursor)

    def apply_default_styling(self):
        """Apply default styling to the debug widget."""
        # Default font for debug console
        font = QFont("Courier New", 10)
        self.debug_console.setFont(font)
        self.command_input.setFont(font)
        self.variable_inspector.setFont(font)

    def apply_settings(self, settings):
        """Apply settings from the settings manager."""
        if not settings:
            return

        # Apply font settings only
        if "font_family" in settings and "font_size" in settings:
            font = QFont(settings["font_family"], settings["font_size"])
            self.debug_console.setFont(font)
            self.command_input.setFont(font)
            self.variable_inspector.setFont(font)

        # Always maintain black background and white text
        self.debug_console.setStyleSheet("""
            QTextEdit {
                background-color: #000000;
                color: #FFFFFF;
                border: none;
                padding: 10px;
            }
        """)

        self.variable_inspector.setStyleSheet("""
            QTextEdit {
                background-color: #000000;
                color: #FFFFFF;
                border: none;
                padding: 10px;
            }
        """)

    def execute_command(self):
        """Execute a debug command entered by the user."""
        command = self.command_input.text().strip()
        if not command:
            return

        # Log the command
        self.log_debug(f"> {command}", "command")

        # Clear the input field
        self.command_input.clear()

        # Process the command
        if command.startswith("print "):
            # Print variable value
            var_name = command[6:].strip()
            if var_name in self.variable_values:
                self.log_debug(f"{var_name} = {self.variable_values[var_name]}", "result")
            else:
                self.log_debug(f"Variable '{var_name}' not found", "error")
        elif command == "clear":
            # Clear debug output
            self.clear_debug_output()
        elif command == "vars":
            # Show all variables
            if self.variable_values:
                for name, value in self.variable_values.items():
                    self.log_debug(f"{name} = {value}", "result")
            else:
                self.log_debug("No variables tracked", "info")
        else:
            # Unknown command
            self.log_debug(f"Unknown command: {command}", "error")

        # Emit signal with command and result
        self.debugCommandExecuted.emit(command, "Command executed")

    def log_debug(self, message, level="debug", timestamp=None):
        """
        Log a debug message with level and optional timestamp.

        Args:
            message: The message to log
            level: The debug level (debug, important, info, error, detail, trace)
            timestamp: Optional timestamp (defaults to current time)
        """
        # Check if debug is enabled
        if not self.debug_enabled_checkbox.isChecked():
            return

        # Check if this level is enabled
        if level in self.debug_level_checkboxes and not self.debug_level_checkboxes[level].isChecked():
            return

        # Get timestamp
        if timestamp is None:
            timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]

        # Set color based on level
        if level == "error":
            color = "#FF5555"  # Red for errors
        elif level == "important":
            color = "#FFAA55"  # Orange for important
        elif level == "info":
            color = "#55FFAA"  # Light green for info
        elif level == "detail":
            color = "#AAAAAA"  # Gray for details
        elif level == "trace":
            color = "#00AAFF"  # Blue for trace
        else:
            color = "#FFFFFF"  # White for regular debug

        # Format the message with timestamp if enabled
        safe_message = html.escape(str(message))
        if self.show_timestamp_checkbox.isChecked():
            formatted_message = f"<span style='color:#777777;'>[{timestamp}]</span> <span style='color:{color};'>{safe_message}</span>"
        else:
            formatted_message = f"<span style='color:{color};'>{safe_message}</span>"

        # Append HTML to debug console
        self.debug_console.append(formatted_message)

        # Scroll to the bottom
        cursor = self.debug_console.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        self.debug_console.setTextCursor(cursor)

    def track_variable(self, name, value, file=None, line=None):
        """
        Track a variable's value.

        Args:
            name: Variable name
            value: Variable value
            file: Source file (optional)
            line: Line number (optional)
        """
        # Store the variable value
        self.variable_values[name] = value

        # Update the variable inspector
        self.update_variable_inspector()

        # Log the variable change if it's a new variable or the value changed
        if file and line:
            self.log_debug(f"Variable {name} = {value} at {file}:{line}", "detail")
        else:
            self.log_debug(f"Variable {name} = {value}", "detail")

    def update_variable_inspector(self):
        """Update the variable inspector with current variable values."""
        if not self.variable_values:
            self.variable_inspector.setHtml("<span style='color:#55AAFF;'>Variable Inspector</span><br>No variables tracked yet")
            return

        # Build HTML for variable display
        html_content = "<span style='color:#55AAFF;'>Variable Inspector</span><br>"

        # Add variables
        for name, value in self.variable_values.items():
            # Determine type color
            if isinstance(value, (int, float)):
                type_color = "#FF9966"  # Orange for numbers
            elif isinstance(value, str):
                type_color = "#66FF99"  # Green for strings
            elif isinstance(value, (list, tuple)):
                type_color = "#9966FF"  # Purple for lists/tuples
            elif isinstance(value, dict):
                type_color = "#FF66FF"  # Pink for dicts
            elif value is None:
                type_color = "#AAAAAA"  # Gray for None
            else:
                type_color = "#66CCFF"  # Blue for other types

            # Format the value
            if isinstance(value, str):
                formatted_value = f'"{value}"'
            else:
                formatted_value = str(value)

            # Add to HTML (escape name/value since they come from arbitrary tracked data)
            safe_name = html.escape(str(name))
            safe_value = html.escape(formatted_value)
            html_content += f"<span style='color:#FFFFFF;'>{safe_name}</span>: <span style='color:{type_color};'>{safe_value}</span><br>"

        # Set the HTML
        self.variable_inspector.setHtml(html_content)

    def add_timing_marker(self, label=None):
        """
        Add a timing marker to the debug output.

        Args:
            label: Optional label for the marker
        """
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]

        if label:
            self.log_debug(f"⏱️ TIMING MARKER: {label}", "important", timestamp)
        else:
            self.log_debug("⏱️ TIMING MARKER", "important", timestamp)

    def set_current_file(self, file_path):
        """Set the current file being debugged."""
        self.current_file = file_path
        self.log_debug(f"Debug context: {file_path}", "info")
