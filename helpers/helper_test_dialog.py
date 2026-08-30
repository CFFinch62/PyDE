from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel,
                            QLineEdit, QPushButton, QTextEdit, QMessageBox,
                            QComboBox, QWidget, QScrollArea)

class HelperTestDialog(QDialog):
    """Dialog for testing helper functions."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Test Helper Function")
        self.setMinimumWidth(500)
        self.setMinimumHeight(400)
        
        # Create main layout
        main_layout = QVBoxLayout(self)
        
        # Create scroll area for content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content_widget = QWidget()
        layout = QVBoxLayout(content_widget)
        
        # Function name selection
        func_layout = QHBoxLayout()
        func_layout.addWidget(QLabel("Function:"))
        self.func_combo = QComboBox()
        self.func_combo.setMinimumWidth(200)
        self.func_combo.currentTextChanged.connect(self.on_function_selected)
        func_layout.addWidget(self.func_combo)
        layout.addLayout(func_layout)
        
        # Arguments input
        args_layout = QHBoxLayout()
        args_layout.addWidget(QLabel("Arguments:"))
        self.args_input = QLineEdit()
        self.args_input.setPlaceholderText("arg1, arg2, ...")
        args_layout.addWidget(self.args_input)
        layout.addLayout(args_layout)
        
        # Container for keyword argument inputs
        self.kwargs_container = QWidget()
        self.kwargs_layout = QVBoxLayout(self.kwargs_container)
        layout.addWidget(self.kwargs_container)
        
        # Result display
        layout.addWidget(QLabel("Result:"))
        self.result_display = QTextEdit()
        self.result_display.setReadOnly(True)
        layout.addWidget(self.result_display)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.test_button = QPushButton("Test Function")
        self.test_button.clicked.connect(self.test_function)
        self.close_button = QPushButton("Close")
        self.close_button.clicked.connect(self.accept)
        button_layout.addWidget(self.test_button)
        button_layout.addWidget(self.close_button)
        layout.addLayout(button_layout)
        
        # Set the scroll area's widget
        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)
        
        # Load function names
        self.load_function_names()
        
    def load_function_names(self):
        """Load function names from the current helper file."""
        try:
            # Get the parent window's helper manager
            helper_manager = self.parent().helper_manager
            
            # Get function names
            function_names = helper_manager.get_function_names()
            
            # Clear and populate combo box
            self.func_combo.clear()
            self.func_combo.addItems(function_names)
            
            # Enable/disable test button based on whether we have functions
            self.test_button.setEnabled(len(function_names) > 0)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load function names: {str(e)}")
            self.test_button.setEnabled(False)
            
    def on_function_selected(self, function_name):
        """Handle function selection and update keyword argument inputs."""
        try:
            # Clear existing keyword argument inputs
            self.clear_kwargs_inputs()
            
            # Clear the result display
            self.result_display.clear()
            
            # Clear the arguments input
            self.args_input.clear()
            
            if not function_name:
                return
                
            # Get the parent window's helper manager
            helper_manager = self.parent().helper_manager
            
            # Get function signature
            sig_info = helper_manager.get_function_signature(function_name)
            
            # Update arguments input placeholder with required parameters
            if sig_info['required']:
                required_args = ', '.join(sig_info['required'])
                self.args_input.setPlaceholderText(f"Required arguments: {required_args}")
            else:
                self.args_input.setPlaceholderText("No required arguments")
            
            # Handle keyword arguments
            if sig_info['optional']:
                # Add label for keyword arguments section
                label = QLabel("Keyword Arguments:")
                self.kwargs_layout.addWidget(label)

                # Create input for each keyword argument
                for name, info in sig_info['optional'].items():
                    input_layout = QHBoxLayout()
                    
                    # Add label with type information
                    type_label = QLabel(f"{name} ({info['type']}):")
                    input_layout.addWidget(type_label)
                    
                    # Add input field with default value
                    input_field = QLineEdit()
                    input_field.setText(str(info['default']))
                    input_layout.addWidget(input_field)
                    
                    # Store the input field
                    self.kwargs_inputs[name] = input_field
                    
                    self.kwargs_layout.addLayout(input_layout)
                    
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load function signature: {str(e)}")
            
    def clear_kwargs_inputs(self):
        """Clear all keyword argument inputs."""
        # Reset the widget-reference dict so stale (deleteLater'd) widgets
        # from a previous function selection are never touched again.
        self.kwargs_inputs = {}

        # Remove all widgets from the layout
        while self.kwargs_layout.count():
            item = self.kwargs_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
            elif item.layout():
                while item.layout().count():
                    sub_item = item.layout().takeAt(0)
                    if sub_item.widget():
                        sub_item.widget().deleteLater()
                item.layout().deleteLater()
        
    def test_function(self):
        """Test the helper function with the provided arguments."""
        try:
            # Get function name from combo box
            func_name = self.func_combo.currentText()
            if not func_name:
                raise ValueError("Please select a function")
                
            # Parse arguments
            args_text = self.args_input.text().strip()
            args = []
            if args_text:
                # Evaluate each argument
                for arg in args_text.split(','):
                    args.append(eval(arg.strip()))
                    
            # Get keyword arguments from input fields
            kwargs = {}
            if hasattr(self, 'kwargs_inputs'):
                for name, input_field in self.kwargs_inputs.items():
                    value = input_field.text().strip()
                    if value:
                        kwargs[name] = eval(value)
                    
            # Get the parent window's helper manager
            helper_manager = self.parent().helper_manager
            
            # Test the function
            result = helper_manager.test_helper_function(func_name, *args, **kwargs)
            
            # Display the result
            self.result_display.setPlainText(str(result))
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to test function: {str(e)}") 