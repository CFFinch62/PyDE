from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTextEdit,
                            QPushButton, QLabel, QLineEdit)
from PyQt6.QtCore import QProcess, pyqtSignal
from PyQt6.QtGui import QFont, QTextCursor, QTextCharFormat, QColor
import re

class ConsoleWidget(QWidget):
    """Widget for displaying code execution output in a tab."""

    # Signal emitted when interactive execution is complete
    executionFinished = pyqtSignal(int, str, float)  # exit_code, output, execution_time

    def __init__(self, parent=None):
        super().__init__(parent)
        # Set dark background for the entire widget
        self.setStyleSheet("background-color: #1A1A1A;")

        # Initialize interactive execution attributes
        self.process = None
        self.execution_start_time = 0
        self.current_output = ""
        self.waiting_for_input = False

        # ANSI escape sequence pattern for cleaning output
        self.ansi_escape_pattern = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')

        self.setup_ui()

    def setup_ui(self):
        """Set up the UI components."""
        # Main layout
        layout = QVBoxLayout(self)

        # Top section with execution info
        info_layout = QHBoxLayout()

        # Execution time label with styling for better visibility
        self.execution_time_label = QLabel("Execution time: 0.0000 seconds")
        self.execution_time_label.setStyleSheet("color: #FFFFFF; background-color: #333333; padding: 5px;")
        info_layout.addWidget(self.execution_time_label)

        # Add spacer to push buttons to the right
        info_layout.addStretch()

        # Clear button with styling to match the dark theme
        self.clear_button = QPushButton("Clear Console")
        self.clear_button.setStyleSheet("""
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
        """)
        self.clear_button.clicked.connect(self.clear_console)
        info_layout.addWidget(self.clear_button)

        layout.addLayout(info_layout)

        # Console output text area
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        layout.addWidget(self.output_text)

        # Input section for interactive programs (hidden by default)
        self.input_layout = QHBoxLayout()

        # Input prompt label
        self.input_prompt_label = QLabel("Input:")
        self.input_prompt_label.setStyleSheet("color: #FFFFFF; background-color: #333333; padding: 5px;")
        self.input_prompt_label.setVisible(False)
        self.input_layout.addWidget(self.input_prompt_label)

        # Input field
        self.input_field = QLineEdit()
        self.input_field.setStyleSheet("""
            QLineEdit {
                background-color: #2D2D2D;
                color: #FFFFFF;
                border: 1px solid #555555;
                padding: 5px;
                font-family: 'Courier New', monospace;
            }
        """)
        self.input_field.setVisible(False)
        self.input_field.returnPressed.connect(self.send_input)
        self.input_layout.addWidget(self.input_field)

        # Send input button
        self.send_input_button = QPushButton("Send")
        self.send_input_button.setStyleSheet("""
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
        """)
        self.send_input_button.setVisible(False)
        self.send_input_button.clicked.connect(self.send_input)
        self.input_layout.addWidget(self.send_input_button)

        layout.addLayout(self.input_layout)

        # Set default styling
        self.apply_default_styling()

    def apply_default_styling(self):
        """Apply default styling to the console widget."""
        # Default font for console output
        font = QFont("Courier New", 10)
        self.output_text.setFont(font)

        # Default colors - black background and white text
        self.output_text.setStyleSheet("""
            QTextEdit {
                background-color: #000000;
                color: #FFFFFF;
                border: none;
                padding: 10px;
            }
        """)

    def apply_settings(self, settings):
        """Apply settings from the settings manager."""
        if not settings:
            return

        # Apply font settings only
        if "font_family" in settings and "font_size" in settings:
            font = QFont(settings["font_family"], settings["font_size"])
            self.output_text.setFont(font)

        # Always use black background and white text, regardless of settings
        self.output_text.setStyleSheet("""
            QTextEdit {
                background-color: #000000;
                color: #FFFFFF;
                border: none;
                padding: 10px;
            }
        """)

    def display_output(self, output, execution_time):
        """Display output and execution time in the console."""
        # Update execution time label
        self.execution_time_label.setText(f"Execution time: {execution_time:.4f} seconds")

        # Set output text
        self.output_text.setPlainText(output)

        # Scroll to the beginning
        cursor = self.output_text.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.Start)
        self.output_text.setTextCursor(cursor)

    def append_output(self, output):
        """Append text to the console output."""
        # Get current text
        current_text = self.output_text.toPlainText()

        # Append new output with separator if there's existing content
        if current_text:
            self.output_text.setPlainText(current_text + "\n\n" + output)
        else:
            self.output_text.setPlainText(output)

        # Scroll to the beginning
        cursor = self.output_text.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.Start)
        self.output_text.setTextCursor(cursor)

    def clear_console(self):
        """Clear the console output."""
        self.output_text.clear()
        self.execution_time_label.setText("Execution time: 0.0000 seconds")

    def run_interactive_code(self, file_path):
        """Run code interactively using QProcess to handle input/output."""
        import time

        # Initialize process if not already created
        if self.process is None:
            self.process = QProcess()
            self.process.readyReadStandardOutput.connect(self.read_process_output)
            self.process.readyReadStandardError.connect(self.read_process_error)
            self.process.finished.connect(self.on_process_finished)

        # Clear previous output and reset state
        self.output_text.clear()
        self.current_output = ""
        self.waiting_for_input = False
        self.hide_input_controls()

        # Start timing execution
        self.execution_start_time = time.time()

        # Start the Python process
        self.process.start("python3", [file_path])

        # Update status
        self.execution_time_label.setText("Running interactive code...")

    def read_process_output(self):
        """Read and process standard output from the running process."""
        data = self.process.readAllStandardOutput()
        text = bytes(data).decode('utf-8', errors='replace')

        # Clean ANSI escape sequences
        clean_text = self.ansi_escape_pattern.sub('', text)

        # Add to current output
        self.current_output += clean_text

        # Check if this looks like an input prompt
        if self.is_input_prompt(clean_text):
            self.show_input_controls()
            self.waiting_for_input = True

        # Display the output
        self.append_to_output(clean_text)

    def read_process_error(self):
        """Read and process standard error from the running process."""
        data = self.process.readAllStandardError()
        text = bytes(data).decode('utf-8', errors='replace')

        # Clean ANSI escape sequences
        clean_text = self.ansi_escape_pattern.sub('', text)

        # Add to current output
        self.current_output += clean_text

        # Display error output in red
        self.append_to_output(clean_text, color="red")

    def terminate_process(self):
        """Terminate the running Python process, if any, so it isn't left orphaned."""
        if self.process and self.process.state() != QProcess.ProcessState.NotRunning:
            self.process.kill()
            self.process.waitForFinished(1000)

    def on_process_finished(self, exit_code, exit_status):
        """Handle process completion."""
        import time

        # Calculate execution time
        execution_time = time.time() - self.execution_start_time

        # Hide input controls
        self.hide_input_controls()

        # Update execution time display
        self.execution_time_label.setText(f"Execution time: {execution_time:.4f} seconds")

        # Emit completion signal
        self.executionFinished.emit(exit_code, self.current_output, execution_time)

    def is_input_prompt(self, text):
        """Check if the text appears to be waiting for user input."""
        # Look for common input patterns
        text_lower = text.lower().strip()

        # Common input prompts
        input_indicators = [
            "enter", "input", "type", "press", "choose", "select",
            ":", "?", ">>", ">>>", "please", "name", "age", "number"
        ]

        # Check if text ends without newline (indicating waiting for input)
        if text and not text.endswith('\n'):
            # Check for input indicators
            for indicator in input_indicators:
                if indicator in text_lower:
                    return True

        return False

    def show_input_controls(self):
        """Show the input controls for user interaction."""
        self.input_prompt_label.setVisible(True)
        self.input_field.setVisible(True)
        self.send_input_button.setVisible(True)
        self.input_field.setFocus()

    def hide_input_controls(self):
        """Hide the input controls."""
        self.input_prompt_label.setVisible(False)
        self.input_field.setVisible(False)
        self.send_input_button.setVisible(False)
        self.waiting_for_input = False

    def send_input(self):
        """Send user input to the running process."""
        if self.process and self.process.state() == QProcess.ProcessState.Running:
            user_input = self.input_field.text()

            # Display the input in the console
            self.append_to_output(user_input + "\n", color="cyan")

            # Send to process
            self.process.write((user_input + "\n").encode('utf-8'))

            # Clear input field
            self.input_field.clear()

            # Hide input controls temporarily
            self.hide_input_controls()

    def append_to_output(self, text, color=None):
        """Append text to the output with optional color formatting."""
        cursor = self.output_text.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)

        if color:
            format = QTextCharFormat()
            format.setForeground(QColor(color))
            cursor.insertText(text, format)
        else:
            cursor.insertText(text)

        # Scroll to bottom
        self.output_text.verticalScrollBar().setValue(
            self.output_text.verticalScrollBar().maximum()
        )
