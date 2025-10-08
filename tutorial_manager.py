import json
from pathlib import Path

class TutorialManager:
    def __init__(self):
        self.tutorial_dir = Path("tutorials")
        self.tutorial_dir.mkdir(exist_ok=True)

    def load_all_tutorials(self):
        """Load all tutorials from individual JSON files."""
        all_tutorials = {}
        
        try:
            for file_path in self.tutorial_dir.glob("*.json"):
                # Skip any non-tutorial files that might be present
                if file_path.name.startswith('_') or file_path.name == 'tutorials.json':
                    continue
                    
                # Get tutorial name from filename (without .json extension)
                tutorial_name = file_path.stem
                    
                try:
                    with open(file_path, 'r') as f:
                        tutorial_data = json.load(f)
                        all_tutorials[tutorial_name] = tutorial_data
                except Exception as e:
                    print(f"Error loading tutorial {tutorial_name}: {e}")
        except Exception as e:
            print(f"Error scanning tutorial directory: {e}")
            
        return all_tutorials

    def get_tutorial(self, tutorial_name):
        """Get a specific tutorial by name."""
        tutorial_file = self.tutorial_dir / f"{tutorial_name}.json"
        
        if tutorial_file.exists():
            try:
                with open(tutorial_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading tutorial {tutorial_name}: {e}")
                
        return None

    def add_tutorial(self, name, title, description, difficulty, steps):
        """Add a new tutorial as an individual file."""
        tutorial_data = {
            "title": title,
            "description": description,
            "difficulty": difficulty,
            "steps": steps
        }
        
        try:
            tutorial_file = self.tutorial_dir / f"{name}.json"
            with open(tutorial_file, 'w') as f:
                json.dump(tutorial_data, f, indent=4)
            return True
        except Exception as e:
            print(f"Error saving tutorial {name}: {e}")
            return False

    def delete_tutorial(self, tutorial_name):
        """Delete a tutorial file."""
        tutorial_file = self.tutorial_dir / f"{tutorial_name}.json"
        
        if tutorial_file.exists():
            try:
                tutorial_file.unlink()
                return True
            except Exception as e:
                print(f"Error deleting tutorial {tutorial_name}: {e}")
                
        return False 