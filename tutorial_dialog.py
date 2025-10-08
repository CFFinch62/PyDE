from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton,
                            QLabel, QTextEdit, QMessageBox, QProgressBar)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QColor

class TutorialDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Tutorial")
        self.setMinimumWidth(600)
        self.setMinimumHeight(400)
        
        # Create layout
        layout = QVBoxLayout()
        
        # Create title label
        self.title_label = QLabel()
        self.title_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(self.title_label)
        
        # Create content area
        self.content_label = QLabel()
        self.content_label.setWordWrap(True)
        layout.addWidget(self.content_label)
        
        # Create progress bar
        self.progress_bar = QProgressBar()
        layout.addWidget(self.progress_bar)
        
        # Create navigation buttons
        button_layout = QHBoxLayout()
        self.prev_button = QPushButton("Previous")
        self.prev_button.clicked.connect(self.previous_step)
        self.next_button = QPushButton("Next")
        self.next_button.clicked.connect(self.next_step)
        self.close_button = QPushButton("Close Tutorial")
        self.close_button.clicked.connect(self.close)
        button_layout.addWidget(self.prev_button)
        button_layout.addWidget(self.next_button)
        button_layout.addWidget(self.close_button)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Initialize tutorial state
        self.current_tutorial = None
        self.current_step = 0
        self.highlight_timer = QTimer()
        self.highlight_timer.timeout.connect(self.update_highlight)
        
        # Load tutorials
        self.load_tutorials()

    def load_tutorials(self):
        """Load tutorials from the tutorial manager."""
        from tutorial_manager import TutorialManager
        self.tutorial_manager = TutorialManager()
        self.tutorials = self.tutorial_manager.load_all_tutorials()

    def start_tutorial(self, tutorial_name):
        """Start a specific tutorial."""
        self.current_tutorial = self.tutorial_manager.get_tutorial(tutorial_name)
        if self.current_tutorial:
            self.current_step = 0
            self.update_display()
            self.show()

    def update_display(self):
        """Update the display with current tutorial step."""
        if not self.current_tutorial:
            return
            
        step = self.current_tutorial["steps"][self.current_step]
        self.title_label.setText(step["title"])
        self.content_label.setText(step["content"])
        
        # Update progress bar
        total_steps = len(self.current_tutorial["steps"])
        self.progress_bar.setMaximum(total_steps - 1)
        self.progress_bar.setValue(self.current_step)
        
        # Update button states
        self.prev_button.setEnabled(self.current_step > 0)
        self.next_button.setEnabled(self.current_step < total_steps - 1)
        
        # Handle step actions
        self.handle_step_action(step)

    def handle_step_action(self, step):
        """Handle the action specified in the current step."""
        action = step.get("action", "none")
        params = step.get("params", {})
        
        if action == "highlight_areas":
            self.highlight_interface_areas()
        elif action == "highlight_button":
            self.highlight_button(params.get("button"))
        elif action == "set_code":
            self.set_code(params.get("code", ""))
        elif action == "select_problem":
            # Check if parent has the method before calling it
            if hasattr(self.parent(), 'load_problem_by_number'):
                self.parent().load_problem_by_number(params.get("problem_number"))
            else:
                # Display a message that this action is not applicable in this app
                QMessageBox.information(self, "Tutorial Note", 
                                      "This tutorial step is for Project Euler problems, which are not available in this Python IDE.")
                # Move to the next step automatically
                QTimer.singleShot(2000, self.next_step)

    def highlight_interface_areas(self):
        """Highlight different areas of the interface."""
        # Get the main window (parent)
        main_window = self.parent()
        if not main_window:
            return
            
        # Create a list of widgets to highlight
        widgets_to_highlight = []
        
        # Add relevant widgets based on the main window structure
        if hasattr(main_window, 'code_editor'):
            widgets_to_highlight.append(main_window.code_editor)
        
        if hasattr(main_window, 'file_browser'):
            widgets_to_highlight.append(main_window.file_browser)
            
        if hasattr(main_window, 'terminal_widget'):
            widgets_to_highlight.append(main_window.terminal_widget)
        
        # Apply a brief highlight animation to each widget
        for widget in widgets_to_highlight:
            self.animate_highlight(widget)
    
    def highlight_button(self, button_name):
        """Highlight a specific button."""
        # Get the main window (parent)
        main_window = self.parent()
        if not main_window:
            return
            
        # If the parent has its own highlight_button method, use that
        if hasattr(main_window, 'highlight_button'):
            main_window.highlight_button(button_name)
            return
            
        # Otherwise, use our own implementation
        button = None
        
        if button_name == "run" and hasattr(main_window, 'run_button'):
            button = main_window.run_button
        elif button_name == "save" and hasattr(main_window, 'save_button'):
            button = main_window.save_button
        elif button_name == "add_helper" and hasattr(main_window, 'add_helper_button'):
            button = main_window.add_helper_button
            
        # Apply highlight animation if button was found
        if button:
            self.animate_highlight(button)
    
    def animate_highlight(self, widget):
        """Apply a highlight animation to a widget."""
        # Store original stylesheet
        original_style = widget.styleSheet()
        
        # Apply highlight style (yellow border)
        highlight_style = "border: 2px solid yellow;"
        widget.setStyleSheet(original_style + highlight_style)
        
        # Create a timer to restore the original style
        QTimer.singleShot(1000, lambda: widget.setStyleSheet(original_style))

    def previous_step(self):
        """Go to the previous step in the tutorial."""
        if self.current_step > 0:
            self.current_step -= 1
            self.update_display()

    def next_step(self):
        """Go to the next step in the tutorial."""
        if self.current_step < len(self.current_tutorial["steps"]) - 1:
            self.current_step += 1
            self.update_display()
        else:
            self.close()

    def update_highlight(self):
        """Update the highlight animation."""
        # Implementation would depend on your interface structure
        pass

    def set_code(self, code):
        """Set code in the editor."""
        main_window = self.parent()
        if not main_window or not hasattr(main_window, 'code_editor'):
            return
        
        # Save the current file reference
        main_window.prev_project = main_window.current_project
        main_window.prev_file = main_window.current_file
        
        # Set tutorial mode - this will prevent saving to an actual file
        main_window.in_tutorial_mode = True
        
        # Clear the current file reference when in tutorial mode
        # This ensures we don't overwrite actual project files
        main_window.current_file = None
        
        # Set the code in the current editor
        if hasattr(main_window, 'code_editor'):
            main_window.code_editor.setPlainText(code)
            # Apply syntax highlighting
            if hasattr(main_window, 'highlighter'):
                main_window.highlighter.rehighlight()
            
        # Update tab title to indicate tutorial mode
        main_window.tab_widget.setTabText(0, "Tutorial Example")

    def closeEvent(self, event):
        """Handle dialog close event - exit tutorial mode."""
        main_window = self.parent()
        if main_window and hasattr(main_window, 'exit_tutorial_mode'):
            main_window.exit_tutorial_mode()
        super().closeEvent(event) 