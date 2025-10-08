import os
import importlib
import sys
import inspect

class HelperTestManager:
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
            params = {}
            for name, param in sig.parameters.items():
                if param.default is not inspect.Parameter.empty:
                    params[name] = {
                        'default': param.default,
                        'type': type(param.default).__name__
                    }
                    
            return params
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return {} 