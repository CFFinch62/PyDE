import os
import importlib.util
import sys
import inspect
from PyQt6.QtCore import QObject, pyqtSignal

class HelperFilesManager(QObject):
    """Manages helper file operations and testing."""
    
    # Signals
    file_opened = pyqtSignal(str, str)  # file_path, content
    file_saved = pyqtSignal(str)  # file_path
    error_occurred = pyqtSignal(str)  # error_message
    
    def __init__(self):
        super().__init__()
        self.current_file = None
        self.current_content = None
        self.helpers_dir = "helpers/user"
        
        # Create helpers directory if it doesn't exist
        os.makedirs(self.helpers_dir, exist_ok=True)
        
    def create_helper_file(self, filename, content=None):
        """Create a new helper file with optional content."""
        try:
            if not filename.endswith('.py'):
                filename += '.py'
                
            file_path = os.path.join(self.helpers_dir, filename)
            
            # Check if file already exists
            if os.path.exists(file_path):
                raise FileExistsError(f"Helper file {filename} already exists")
                
            # Use default template if no content provided
            if content is None:
                content = '''"""
Helper functions for Python development
"""

def example_function(arg1, arg2=None):
    """
    Example helper function.
    
    Args:
        arg1: First argument
        arg2: Optional second argument
        
    Returns:
        Result of the operation
    """
    # Your code here
    pass

# Add more helper functions below
'''
            
            # Create the file
            with open(file_path, 'w') as f:
                f.write(content)
                
            self.current_file = file_path
            self.current_content = content
            
            self.file_saved.emit(file_path)
            return True
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return False
            
    def load_helper_file(self, filename):
        """Load a helper file into the editor."""
        try:
            if not filename.endswith('.py'):
                filename += '.py'
                
            # Prevent loading the __init__.py file
            if filename == '__init__.py':
                raise PermissionError("Cannot edit the system file __init__.py as it is required for the helper module system.")
                
            file_path = os.path.join(self.helpers_dir, filename)
            
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"Helper file {filename} not found")
                
            with open(file_path, 'r') as f:
                content = f.read()
                
            self.current_file = file_path
            self.current_content = content
            
            self.file_opened.emit(file_path, content)
            return True
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return False
            
    def save_helper_file(self, content):
        """Save content to the current helper file."""
        try:
            if not self.current_file:
                raise ValueError("No helper file is currently open")
                
            with open(self.current_file, 'w') as f:
                f.write(content)
                
            self.current_content = content
            self.file_saved.emit(self.current_file)
            return True
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return False
            
    def delete_helper_file(self, filename):
        """Delete a helper file."""
        try:
            if not filename.endswith('.py'):
                filename += '.py'
                
            # Prevent deleting the __init__.py file
            if filename == '__init__.py':
                raise PermissionError("Cannot delete the system file __init__.py as it is required for the helper module system.")
                
            file_path = os.path.join(self.helpers_dir, filename)
            
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"Helper file {filename} not found")
                
            os.remove(file_path)
            
            # Clear current file if it was deleted
            if self.current_file == file_path:
                self.current_file = None
                self.current_content = None
                
            return True
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return False
            
    def list_helper_files(self):
        """List all available helper files."""
        try:
            files = []
            for filename in os.listdir(self.helpers_dir):
                # Skip __init__.py file to protect it from user editing
                if filename.endswith('.py') and filename != '__init__.py':
                    files.append(filename)
            return files
        except Exception as e:
            self.error_occurred.emit(str(e))
            return []
            
    def test_helper_function(self, function_name, *args, **kwargs):
        """Test a function from the current helper file."""
        try:
            if not self.current_file:
                raise ValueError("No helper file is currently open")
                
            # Get the module name from the file path
            module_name = os.path.splitext(os.path.basename(self.current_file))[0]
            
            # Load the module
            spec = importlib.util.spec_from_file_location(module_name, self.current_file)
            module = importlib.util.module_from_spec(spec)
            sys.modules[module_name] = module
            spec.loader.exec_module(module)
            
            # Get the function
            if not hasattr(module, function_name):
                raise AttributeError(f"Function {function_name} not found in {module_name}")
                
            func = getattr(module, function_name)
            
            # Test the function
            result = func(*args, **kwargs)
            return result
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return None
            
    def get_import_statement(self, filename):
        """Generate the import statement for a helper file."""
        try:
            if not filename.endswith('.py'):
                filename += '.py'
                
            module_name = os.path.splitext(filename)[0]
            return f"from helpers.user.{module_name} import *"
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return None

    def get_function_names(self):
        """Get a list of function names from the current helper file."""
        try:
            if not self.current_file:
                raise ValueError("No helper file is currently open")
                
            # Get the module name from the file path
            module_name = os.path.splitext(os.path.basename(self.current_file))[0]
            
            # Load the module
            spec = importlib.util.spec_from_file_location(module_name, self.current_file)
            module = importlib.util.module_from_spec(spec)
            sys.modules[module_name] = module
            spec.loader.exec_module(module)
            
            # Get all function names from the module
            function_names = []
            for name in dir(module):
                if callable(getattr(module, name)) and not name.startswith('_'):
                    function_names.append(name)
                    
            return sorted(function_names)
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return []

    def get_function_signature(self, function_name):
        """Get the signature information for a function."""
        try:
            if not self.current_file:
                raise ValueError("No helper file is currently open")
                
            # Get the module name from the file path
            module_name = os.path.splitext(os.path.basename(self.current_file))[0]
            
            # Load the module
            spec = importlib.util.spec_from_file_location(module_name, self.current_file)
            module = importlib.util.module_from_spec(spec)
            sys.modules[module_name] = module
            spec.loader.exec_module(module)
            
            # Get the function
            if not hasattr(module, function_name):
                raise AttributeError(f"Function {function_name} not found in {module_name}")
                
            func = getattr(module, function_name)
            
            # Get function signature
            sig = inspect.signature(func)
            
            # Get parameter information
            params = {
                'required': [],
                'optional': {}
            }
            
            for name, param in sig.parameters.items():
                if param.default is inspect.Parameter.empty:
                    # Required parameter
                    params['required'].append(name)
                else:
                    # Optional parameter with default value
                    params['optional'][name] = {
                        'default': param.default,
                        'type': type(param.default).__name__
                    }
                    
            return params
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return {'required': [], 'optional': {}} 