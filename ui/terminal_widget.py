"""
Terminal widget for PyDE.

This module provides a terminal widget that can be embedded in the PyDE application.
"""

import os
import time
import sys
import re
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QComboBox, QPushButton, QTextEdit, QLineEdit, QApplication)
from PyQt6.QtCore import Qt, QProcess, QTimer, QProcessEnvironment, pyqtSignal
from PyQt6.QtGui import QTextCharFormat, QColor

class TerminalWidget(QWidget):
    """Terminal widget that provides a interactive shell within the application."""
    
    # Signal emitted when the terminal process finishes
    processFinished = pyqtSignal(int, str)
    
    # Regex pattern to match ANSI escape sequences
    ANSI_ESCAPE_PATTERN = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
    
    def __init__(self, parent=None):
        """Initialize the terminal widget."""
        super().__init__(parent)
        
        # Set up layout
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        # Add terminal control toolbar
        self.toolbar_layout = QHBoxLayout()
        self.toolbar_layout.setContentsMargins(5, 5, 5, 5)
        
        # Add shell selection dropdown
        shell_label = QLabel("Shell:")
        self.shell_selector = QComboBox()
        
        # Add shell options based on OS
        if os.name == 'posix':  # Linux/Unix/Mac
            # Default shells for Unix-like systems
            shells = ["bash", "zsh", "python"]
            
            # Check if we're on macOS (Darwin)
            if sys.platform == 'darwin':
                # macOS might have zsh as default
                default_shell = "zsh"
            else:
                # Get current shell from environment
                default_shell = os.environ.get('SHELL', '/bin/bash').split('/')[-1]
                
            self.shell_selector.addItems(shells)
            index = self.shell_selector.findText(default_shell)
            if index >= 0:
                self.shell_selector.setCurrentIndex(index)
        else:  # Windows
            # Windows-specific shells
            self.shell_selector.addItems(["cmd", "powershell", "python"])
            # Default to PowerShell on modern Windows
            self.shell_selector.setCurrentIndex(1)  # PowerShell
            
        self.restart_btn = QPushButton("Restart")
        self.close_btn = QPushButton("Hide Terminal")
        
        self.toolbar_layout.addWidget(shell_label)
        self.toolbar_layout.addWidget(self.shell_selector)
        self.toolbar_layout.addStretch(1)
        self.toolbar_layout.addWidget(self.restart_btn)
        self.toolbar_layout.addWidget(self.close_btn)
        
        self.layout.addLayout(self.toolbar_layout)
        
        # Create terminal output widget
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setStyleSheet("""
            QTextEdit {
                background-color: #1E1E1E;
                color: #FFFFFF;
                font-family: 'Consolas', monospace;
                font-size: 10pt;
            }
        """)
        
        # Enable context menu for output
        self.output.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.output.customContextMenuRequested.connect(self.show_context_menu)
        
        # Create terminal input widget
        self.input = QLineEdit()
        self.input.setStyleSheet("""
            QLineEdit {
                background-color: #2D2D2D;
                color: #FFFFFF;
                font-family: 'Consolas', monospace;
                font-size: 10pt;
                border: none;
                padding: 5px;
            }
        """)
        self.input.returnPressed.connect(self.send_command)
        
        # Add terminal widgets to layout
        self.layout.addWidget(self.output)
        self.layout.addWidget(self.input)
        
        # Create process for terminal
        self.process = QProcess()
        self.process.readyReadStandardOutput.connect(self.read_output)
        self.process.readyReadStandardError.connect(self.read_error)
        self.process.finished.connect(self.on_process_finished)
        
        # Add command history support
        self.history = []
        self.history_index = -1
        self.input.installEventFilter(self)
        
        # Connect buttons
        self.restart_btn.clicked.connect(self.restart)
        
        # Connect shell selector to restart when changed
        self.shell_selector.currentIndexChanged.connect(self.restart)
        
        # Initialize state
        self.working_directory = os.getcwd()
        self.shell = self.shell_selector.currentText()
        self.is_running = False
        self.in_python_block = False
    
    def eventFilter(self, obj, event):
        """Event filter to handle keyboard events in terminal input."""
        
        if obj == self.input and event.type() == event.Type.KeyPress:
            # Handle up/down keys for history
            if event.key() == Qt.Key.Key_Up:
                # Navigate up in history
                if self.history and self.history_index < len(self.history) - 1:
                    self.history_index += 1
                    self.input.setText(self.history[self.history_index])
                return True
            elif event.key() == Qt.Key.Key_Down:
                # Navigate down in history
                if self.history_index > 0:
                    self.history_index -= 1
                    self.input.setText(self.history[self.history_index])
                elif self.history_index == 0:
                    self.history_index = -1
                    self.input.clear()
                return True
            # Handle Ctrl+L to clear terminal (common Unix shortcut)
            elif event.key() == Qt.Key.Key_L and event.modifiers() == Qt.KeyboardModifier.ControlModifier:
                self.clear_terminal()
                return True
                
        return super().eventFilter(obj, event)
    
    def start(self, working_directory=None):
        """Start the terminal with the selected shell."""
        self.shell = self.shell_selector.currentText()
        
        # Use provided working directory or current one
        if working_directory:
            self.working_directory = working_directory
        
        # Set the working directory
        self.process.setWorkingDirectory(self.working_directory)
        
        # Clear the terminal output
        self.output.clear()
        
        # Add initial message with directory information
        cursor = self.output.textCursor()
        cursor.insertText(f"Starting {self.shell} in {self.working_directory}...\n")
        
        # Add a visible "fake" prompt to give immediate feedback
        if self.shell == "zsh" or self.shell == "bash":
            prompt_text = "$ "
        elif self.shell == "python":
            prompt_text = ">>> "
        else:  # Windows or other
            prompt_text = "> "
            
        cursor.insertText(prompt_text)
        
        # Create a new process environment
        env = QProcessEnvironment.systemEnvironment()
        
        # Add custom environment variables
        env.insert("TERM", "dumb")  # Use 'dumb' terminal type to avoid escape sequences
        
        # Force command prompt to show in some shells
        if self.shell == "zsh" or self.shell == "bash":
            env.insert("PROMPT", "$ ")  # Simplified prompt to avoid encoding issues
            env.insert("PS1", "$ ")     # For bash
            env.insert("RPROMPT", "")   # No right prompt
            env.insert("CLICOLOR", "0") # Turn off terminal coloring
        
        # Set environment for the process
        self.process.setProcessEnvironment(env)
        
        # Start the process with the selected shell
        if os.name == 'posix':  # Linux/Unix/Mac
            if self.shell == "python":
                # For Python, use the embedded approach with code.interact()
                # This avoids issues with conda Python and launching new instances
                
                # Find the system's Python
                python_path = "/usr/bin/python3"
                # Check if it exists, otherwise use sys.executable
                if not os.path.exists(python_path):
                    python_path = sys.executable
                
                # Run Python with a simple script that starts the interactive interpreter
                # Avoid using -i which can trigger IDE behavior in some Python installs
                self.process.start(python_path, ["-c", "import code; code.interact(banner='Python ' + '.'.join(map(str, __import__('sys').version_info[:3])))"])
                
                # Add a welcome message
                QTimer.singleShot(300, lambda: self.process.write(b"# Python interactive terminal\n"))
            else:
                # For Unix shells, check which shell to use
                if self.shell == "zsh":
                    # Try to locate zsh
                    shell_path = "/usr/bin/zsh"
                    if not os.path.exists(shell_path):
                        # Try alternative locations
                        for path in ["/bin/zsh", "/usr/local/bin/zsh"]:
                            if os.path.exists(path):
                                shell_path = path
                                break
                    self.process.start(shell_path, [])
                    # Force a command to ensure proper setup
                    QTimer.singleShot(300, lambda: self.process.write(b"TERM=dumb\nclear\n"))
                elif self.shell == "bash":
                    # Try to locate bash
                    shell_path = "/usr/bin/bash"
                    if not os.path.exists(shell_path):
                        # Try alternative locations
                        for path in ["/bin/bash", "/usr/local/bin/bash"]:
                            if os.path.exists(path):
                                shell_path = path
                                break
                    self.process.start(shell_path, ["--norc"])  # Don't load bashrc to avoid prompt customizations
                    # Send commands to set a simple prompt and avoid escape sequences
                    QTimer.singleShot(300, lambda: self.process.write(b"PS1='$ '\n"))
                else:
                    # Fallback to standard shell
                    self.process.start(self.shell, [])
                    QTimer.singleShot(300, lambda: self.process.write(b"clear\n"))
        else:  # Windows
            if self.shell == "powershell":
                self.process.start("powershell.exe", ["-NoExit", "-Command", "$Host.UI.RawUI.WindowTitle='PyDE Terminal'"])
            elif self.shell == "python":
                # For Python on Windows, use a similar approach to avoid issues
                python_path = sys.executable
                self.process.start(python_path, ["-c", "import code; code.interact(banner='Python ' + '.'.join(map(str, __import__('sys').version_info[:3])))"])
            else:  # cmd
                self.process.start("cmd.exe", [])
        
        self.is_running = True
        
        # Process events to ensure UI responsiveness
        QApplication.processEvents()
    
    def restart(self):
        """Restart the terminal."""
        if self.process.state() != QProcess.ProcessState.NotRunning:
            self.process.kill()
            # Block briefly until the old process actually exits, so we
            # don't start a new one on the same QProcess while it's still
            # shutting down.
            self.process.waitForFinished(2000)
        self.start()

    def terminate_process(self):
        """Terminate the running shell process, if any, so it isn't left orphaned."""
        if self.process.state() != QProcess.ProcessState.NotRunning:
            self.process.kill()
            self.process.waitForFinished(1000)
    
    def read_output(self):
        """Read and display standard output from the terminal process."""
        data = self.process.readAllStandardOutput()
        text = bytes(data).decode('utf-8', errors='replace')
        
        # Strip ANSI escape sequences
        stripped_text = self.ANSI_ESCAPE_PATTERN.sub('', text)
        
        # Add output directly to the cursor position
        cursor = self.output.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.output.setTextCursor(cursor)
        cursor.insertText(stripped_text)
        
        # Scroll to bottom
        self.output.verticalScrollBar().setValue(
            self.output.verticalScrollBar().maximum()
        )
    
    def read_error(self):
        """Read and display standard error from the terminal process."""
        
        data = self.process.readAllStandardError()
        text = bytes(data).decode('utf-8', errors='replace')
        
        # Strip ANSI escape sequences
        stripped_text = self.ANSI_ESCAPE_PATTERN.sub('', text)
        
        # Special handling for Python error output
        if self.shell == "python" and stripped_text.strip():
            # Python errors/warnings often need special handling for coloring
            cursor = self.output.textCursor()
            format = QTextCharFormat()
            
            # Detect error types for better coloring
            if "Error:" in stripped_text or "Exception:" in stripped_text or "Traceback" in stripped_text:
                format.setForeground(QColor("red"))  # Errors in red
            elif "Warning:" in stripped_text:
                format.setForeground(QColor("orange"))  # Warnings in orange
            else:
                format.setForeground(QColor("red"))  # Default to red for stderr
                
            cursor.movePosition(cursor.MoveOperation.End)
            self.output.setTextCursor(cursor)
            cursor.insertText(stripped_text)
            
            # Ensure a prompt is shown after errors
            if stripped_text.strip().endswith(">>>") or stripped_text.endswith("... "):
                # Already has a prompt, don't add another
                pass
            else:
                # Add a Python prompt after the error message
                cursor.insertText("\n>>> ")
        else:
            # Standard error handling for other shells
            cursor = self.output.textCursor()
            format = QTextCharFormat()
            format.setForeground(QColor("red"))
            cursor.movePosition(cursor.MoveOperation.End)
            self.output.setTextCursor(cursor)
            cursor.insertText(stripped_text, format)
        
        # Scroll to bottom
        self.output.verticalScrollBar().setValue(
            self.output.verticalScrollBar().maximum()
        )
    
    def get_prompt_text(self):
        """Get the appropriate prompt text based on current shell."""
        if self.shell == "zsh" or self.shell == "bash":
            return "$ "
        elif self.shell == "python":
            return ">>> "
        else:  # Windows or other
            return "> "
    
    def send_command(self):
        """Send the command from the input line to the terminal process."""
        
        if self.process.state() == QProcess.ProcessState.Running:
            command = self.input.text()
            
            # Skip if empty command
            if not command.strip():
                return
            
            # Handle special commands
            if command.strip() == "clear" or (os.name == 'nt' and command.strip() == "cls"):
                # For Python shell, use a Python-specific clear approach
                if self.shell == "python":
                    self.output.clear()
                    # Add Python prompt after clearing
                    cursor = self.output.textCursor()
                    cursor.insertText(">>> ")
                    # No need to send clear to Python interpreter
                else:
                    # Use regular clear for other shells
                    self.clear_terminal()
                return
                
            # Get appropriate prompt
            prompt = self.get_prompt_text()
            
            # Special handling for Python shell
            if self.shell == "python":
                # Check if the command ends with a colon (indicating a block start)
                # or if it's a continuation of a multiline statement
                if (command.strip().endswith(":") or 
                    command.strip().endswith("\\") or 
                    self.in_python_block):
                    self.in_python_block = True
                    prompt = "... "  # Python continuation prompt
                else:
                    # Regular Python prompt
                    self.in_python_block = False
            
            # Append newline for execution
            command_with_nl = command + "\n"
            
            # Echo command to the output with proper prompt
            cursor = self.output.textCursor()
            format = QTextCharFormat()
            
            # Move to end and insert prompt
            cursor.movePosition(cursor.MoveOperation.End)
            self.output.setTextCursor(cursor)
            
            # Insert prompt (normal color)
            cursor.insertText(prompt)
            
            # Insert command (cyan color)
            format.setForeground(QColor("cyan"))
            cursor.insertText(f"{command}\n", format)
            
            # Add to command history (without newline)
            command_text = command.strip()
            if command_text and (not self.history or command_text != self.history[0]):
                self.history.insert(0, command_text)
                # Limit history size
                if len(self.history) > 50:
                    self.history = self.history[:50]
            # Reset history index
            self.history_index = -1
            
            # Send to process
            self.process.write(command_with_nl.encode('utf-8'))
            
            # Clear input line
            self.input.clear()
            
            # Force scrolling to the bottom of the output
            self.output.verticalScrollBar().setValue(
                self.output.verticalScrollBar().maximum()
            )
            
            # Process events and refocus input
            QApplication.processEvents()
            self.input.setFocus()
        else:
            self.output.append("Terminal is not running. Starting...")
            self.start()
            # Refocus input after starting
            QTimer.singleShot(100, self.input.setFocus)
    
    def on_process_finished(self, exit_code, exit_status):
        """Handle terminal process finishing."""
        self.output.append(f"\nProcess exited with code {exit_code}")
        self.is_running = False
        self.processFinished.emit(exit_code, "Terminal process finished")
    
    def run_command(self, command):
        """Run a specific command in the terminal."""
        
        # Make sure terminal is running
        if self.process.state() != QProcess.ProcessState.Running:
            self.start()
            # Give it a moment to start
            QApplication.processEvents()
            time.sleep(0.5)
            QApplication.processEvents()
        
        # Handle special commands
        if command.strip() == "clear" or (os.name == 'nt' and command.strip() == "cls"):
            self.clear_terminal()
            return
        
        # Special handling for Python shell
        if self.shell == "python":
            # In Python mode, just send the command directly
            # Don't process paths since Python expects raw paths
            pass
        else:
            # Process the command - if it's a Python command with a path, ensure it's correct
            if command.startswith("python "):
                # Extract the file path part
                parts = command.split(" ", 1)
                if len(parts) > 1:
                    path = parts[1].strip('"\'')
                    
                    # Handle "projects/" path prefix
                    if "projects/" in path or "projects\\" in path:
                        # Convert projects/Project/file.py to just file.py if we're already in the project dir
                        
                        # Split using appropriate separator based on OS
                        if os.name == 'nt':  # Windows
                            separator = '\\'
                            if '/' in path:  # Handle forward slashes in Windows too
                                separator = '/'
                        else:
                            separator = '/'
                            
                        file_parts = path.split(separator)
                        
                        # Check if path contains "projects" directory
                        if 'projects' in file_parts:
                            projects_index = file_parts.index('projects')
                            if len(file_parts) >= projects_index + 3:
                                # We're trying to run a file with a path that includes
                                # projects/Project/... but the terminal's cwd is already
                                # that project directory, so use the path relative to
                                # the project root (preserving any subdirectories).
                                relative_parts = file_parts[projects_index + 2:]
                                relative_path = separator.join(relative_parts)
                                command = f"python \"{relative_path}\""
        
        # Get appropriate prompt
        prompt = self.get_prompt_text()
        
        # Create the command to run
        command_text = f"{command}\n"
        
        # Echo command to the output
        cursor = self.output.textCursor()
        format = QTextCharFormat()
        
        # Move to end of text
        cursor.movePosition(cursor.MoveOperation.End)
        self.output.setTextCursor(cursor)
        
        # Insert prompt (normal color)
        cursor.insertText(f"\n{prompt}")
        
        # Insert command (yellow color for programmatic commands)
        format.setForeground(QColor("yellow"))
        cursor.insertText(f"{command}\n", format)
        
        # Process events to update UI
        QApplication.processEvents()
        
        # Send to process
        self.process.write(command_text.encode('utf-8'))
        
        # Process events again and set focus
        QApplication.processEvents()
        self.input.setFocus()
    
    def show_context_menu(self, pos):
        """Show context menu for the terminal output."""
        from PyQt6.QtWidgets import QMenu
        from PyQt6.QtGui import QAction
        
        menu = QMenu()
        
        # Add clear action
        clear_action = QAction("Clear", self)
        clear_action.triggered.connect(self.clear_terminal)
        menu.addAction(clear_action)
        
        # Add copy action
        copy_action = QAction("Copy", self)
        copy_action.triggered.connect(self.copy_selection)
        menu.addAction(copy_action)
        
        # Add paste action
        paste_action = QAction("Paste", self)
        paste_action.triggered.connect(self.paste_clipboard)
        menu.addAction(paste_action)
        
        # Show menu at cursor position
        menu.exec(self.output.mapToGlobal(pos))
    
    def clear_terminal(self):
        """Clear the terminal output."""
        
        # Clear the output
        self.output.clear()
        
        # Special handling for Python shell
        if self.shell == "python":
            # Python doesn't have a clear command, just show the prompt
            cursor = self.output.textCursor()
            cursor.insertText(">>> ")
        else:
            # For other shells, send appropriate clear command based on OS and shell
            if self.process.state() == QProcess.ProcessState.Running:
                if os.name == 'nt':  # Windows
                    if self.shell == "powershell":
                        self.process.write(b"Clear-Host\n")
                    else:  # CMD
                        self.process.write(b"cls\n")
                else:  # Unix/Mac
                    self.process.write(b"clear\n")
                
                # Add a fake prompt to provide visual feedback that terminal is ready
                cursor = self.output.textCursor()
                
                # Format depends on the shell
                if self.shell == "zsh" or self.shell == "bash":
                    prompt_text = "$ "
                elif self.shell == "powershell":
                    prompt_text = "PS> "
                elif self.shell == "cmd":
                    prompt_text = "> "
                else:  # Other
                    prompt_text = "> "
                    
                cursor.insertText(prompt_text)
        
        # Process events and refocus input
        QApplication.processEvents()
        self.input.setFocus()
    
    def copy_selection(self):
        """Copy selected text to clipboard."""
        self.output.copy()
    
    def paste_clipboard(self):
        """Paste clipboard content to input line."""
        
        # Get clipboard content
        clipboard = QApplication.clipboard()
        text = clipboard.text()
        
        if text:
            # Set input text to clipboard content
            self.input.setText(text)
            self.input.setFocus() 