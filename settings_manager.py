import json
import os
import sys
from pathlib import Path
from PyQt6.QtGui import QFont, QColor
from PyQt6.QtWidgets import QListWidget, QTreeWidget, QTreeView

class SettingsManager:
    def __init__(self):
        self.settings_file = self._get_settings_path()
        self.settings = self._load_settings()

    def _get_settings_path(self):
        """Get the path to the settings file in the local project directory."""
        # Get the directory where the script is located
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # Create a settings directory in the project folder
        settings_dir = os.path.join(current_dir, 'settings')
        os.makedirs(settings_dir, exist_ok=True)
        # Return path to settings.json in the settings directory
        return os.path.join(settings_dir, 'settings.json')

    def _load_settings(self):
        """Load settings from file or return defaults if file doesn't exist."""
        default_settings = {
            "browser_display": {
                "font_family": "Arial",
                "font_size": 12,
                "text_color": "#000000",
                "background_color": "#FFFFFF"
            },
            "code_editor": {
                "font_family": "Courier New",
                "font_size": 12,
                "text_color": "#000000",
                "background_color": "#FFFFFF"
            },
            "helper_editor": {
                "font_family": "Courier New",
                "font_size": 12,
                "text_color": "#000000",
                "background_color": "#FFFFFF"
            },
            "template_code_preview": {
                "font_family": "Courier New",
                "font_size": 12,
                "text_color": "#000000",
                "background_color": "#FFFFFF"
            },
            "data_files": {
                "font_family": "Courier New",
                "font_size": 12,
                "text_color": "#FFFF00",  # Yellow
                "background_color": "#000066"  # Dark blue
            },
            "syntax_highlighting": {
                "keywords": "#569CD6",
                "strings": "#CE9178",
                "numbers": "#E07912",
                "comments": "#6A9955",
                "operators": "#DCDCAA",
                "functions": "#DCDCAA",
                "punctuation": "#D4D4D4"
            }
        }
        
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    loaded_settings = json.load(f)
                    # Ensure all default settings are present
                    for category, defaults in default_settings.items():
                        if category not in loaded_settings:
                            loaded_settings[category] = defaults
                        elif category == "syntax_highlighting":
                            # Ensure all syntax highlighting elements are present
                            for element, default_color in defaults.items():
                                if element not in loaded_settings[category]:
                                    loaded_settings[category][element] = default_color
                    return loaded_settings
        except Exception as e:
            print(f"Error loading settings: {e}")
        
        return default_settings

    def save_settings(self):
        """Save current settings to file."""
        try:
            with open(self.settings_file, 'w') as f:
                json.dump(self.settings, f, indent=4)
        except IOError:
            pass

    def get_browser_display_settings(self):
        """Get settings for project and file browser display areas."""
        return self.settings["browser_display"]

    def get_code_editor_settings(self):
        """Get settings for code editor area."""
        return self.settings["code_editor"]

    def get_helper_editor_settings(self):
        """Get helper editor settings."""
        return self.settings.get("helper_editor", {
            "font_family": "Courier New",
            "font_size": 12,
            "text_color": "#000000",
            "background_color": "#FFFFFF"
        })

    def get_templates_editor_settings(self):
        """Get the templates editor settings."""
        return self.settings.get("template_code_preview", {
            "font_family": "Courier New",
            "font_size": 12,
            "text_color": "#000000",
            "background_color": "#FFFFFF"
        })

    def get_data_files_settings(self):
        """Get the current data files settings."""
        return self.settings.get("data_files", {
            "font_family": "Courier New",
            "font_size": 12,
            "text_color": "#FFFF00",  # Yellow
            "background_color": "#000066"  # Dark blue
        })

    def get_syntax_highlighting_settings(self):
        """Get the current syntax highlighting settings."""
        return self.settings.get("syntax_highlighting", {
            "keywords": "#569CD6",
            "strings": "#CE9178",
            "numbers": "#E07912",
            "comments": "#6A9955",
            "operators": "#DCDCAA",
            "functions": "#DCDCAA",
            "punctuation": "#D4D4D4"
        })

    def get_highlighting_color(self, element):
        """Get the color for a specific syntax highlighting element."""
        if not hasattr(self, 'settings'):
            self.settings = self._load_settings()
        return self.settings.get("syntax_highlighting", {}).get(element, "#000000")

    def update_browser_display_settings(self, font_family, font_size, text_color, background_color):
        """Update browser display settings."""
        self.settings["browser_display"] = {
            "font_family": font_family,
            "font_size": font_size,
            "text_color": text_color,
            "background_color": background_color
        }
        self.save_settings()

    def update_code_editor_settings(self, font_family, font_size, text_color, background_color):
        """Update code editor settings."""
        self.settings["code_editor"] = {
            "font_family": font_family,
            "font_size": font_size,
            "text_color": text_color,
            "background_color": background_color
        }
        self.save_settings()

    def update_helper_editor_settings(self, font_family, font_size, text_color, background_color):
        """Update helper editor settings."""
        if "helper_editor" not in self.settings:
            self.settings["helper_editor"] = {}
        self.settings["helper_editor"].update({
            "font_family": font_family,
            "font_size": font_size,
            "text_color": text_color,
            "background_color": background_color
        })
        self.save_settings()

    def update_templates_editor_settings(self, font_family, font_size, text_color, background_color):
        """Update the templates editor settings."""
        if "template_code_preview" not in self.settings:
            self.settings["template_code_preview"] = {}
        self.settings["template_code_preview"].update({
            "font_family": font_family,
            "font_size": font_size,
            "text_color": text_color,
            "background_color": background_color
        })
        self.save_settings()

    def update_data_files_settings(self, settings):
        """Update the data files settings."""
        if "data_files" not in self.settings:
            self.settings["data_files"] = {}
        self.settings["data_files"].update(settings)
        self.save_settings()

    def update_highlighting_colors(self, colors):
        """Update syntax highlighting colors."""
        if "syntax_highlighting" not in self.settings:
            self.settings["syntax_highlighting"] = {}
        self.settings["syntax_highlighting"].update(colors)
        self.save_settings()

    def apply_browser_display_settings(self, widget):
        """Apply browser display settings to a widget."""
        settings = self.get_browser_display_settings()
        
        # Apply styles only to QListWidget, QTreeWidget, and QTreeView
        if isinstance(widget, (QListWidget, QTreeWidget, QTreeView)):
            widget.setStyleSheet(f"""
                QListWidget, QTreeWidget, QTreeView {{
                    color: {settings['text_color']};
                    background-color: {settings['background_color']};
                    font-family: {settings['font_family']};
                    font-size: {settings['font_size']}pt;
                    padding: 4px;
                    border: 1px solid #666666;
                }}
                QListWidget::item:selected, QTreeWidget::item:selected, QTreeView::item:selected {{
                    background-color: #0066cc;
                    color: white;
                }}
            """)
        elif hasattr(widget, 'tree_view'):  # Handle FileTreeWidget
            widget.tree_view.setStyleSheet(f"""
                QTreeView {{
                    color: {settings['text_color']};
                    background-color: {settings['background_color']};
                    font-family: {settings['font_family']};
                    font-size: {settings['font_size']}pt;
                    padding: 4px;
                    border: 1px solid #666666;
                }}
                QTreeView::item:selected {{
                    background-color: #0066cc;
                    color: white;
                }}
            """)

    def apply_code_editor_settings(self, text_edit):
        """Apply saved settings to a code editor QTextEdit or QPlainTextEdit."""
        settings = self.get_code_editor_settings()
        font = QFont(settings["font_family"], settings["font_size"])
        text_edit.setFont(font)
        
        # Determine the widget type for the stylesheet
        widget_type = "QPlainTextEdit" if hasattr(text_edit, "setLineWrapMode") and hasattr(text_edit, "setTabStopDistance") else "QTextEdit"
        
        text_edit.setStyleSheet(f"""
            {widget_type} {{
                background-color: {settings["background_color"]};
                color: {settings["text_color"]};
                border: none;
                padding: 10px;
                font-family: '{settings["font_family"]}';
            }}
        """)

    def apply_helper_editor_settings(self, text_edit):
        """Apply saved settings to a helper editor QTextEdit."""
        settings = self.get_helper_editor_settings()
        
        # Set font
        font = QFont(settings["font_family"], settings["font_size"])
        text_edit.setFont(font)
        
        # Determine the widget type for the stylesheet
        widget_type = "QPlainTextEdit" if hasattr(text_edit, "setLineWrapMode") and hasattr(text_edit, "setTabStopDistance") else "QTextEdit"
        
        # Set colors with full styling
        text_edit.setStyleSheet(f"""
            {widget_type} {{
                background-color: {settings['background_color']};
                color: {settings['text_color']};
                border: none;
                padding: 10px;
                font-family: '{settings['font_family']}';
            }}
        """)

    def apply_templates_editor_settings(self, text_edit):
        """Apply templates editor settings to a text edit widget."""
        settings = self.get_templates_editor_settings()
        text_edit.setFont(QFont(settings["font_family"], settings["font_size"]))
        text_edit.setStyleSheet(f"""
            QPlainTextEdit {{
                background-color: {settings['background_color']};
                color: {settings['text_color']};
                border: none;
                padding: 10px;
                font-family: '{settings['font_family']}';
            }}
        """)

    def apply_data_files_settings(self, widget):
        """Apply data files settings to a widget."""
        settings = self.get_data_files_settings()
        font = QFont(settings["font_family"], settings["font_size"])
        widget.setFont(font)
        widget.setStyleSheet(f"""
            QTextEdit {{
                color: {settings["text_color"]};
                background-color: {settings["background_color"]};
                border: none;
                padding: 5px;
            }}
            QTextEdit:focus {{
                border: 1px solid #0078D7;
            }}
        """)

    def get_settings(self):
        """Get the current settings."""
        return self.settings

    def set_settings(self, settings):
        """Set new settings."""
        self.settings = settings
        self.save_settings()

    def save_app_theme(self, theme_name):
        """Save the current app theme to a theme file."""
        theme = {
            "name": theme_name,
            "browser_display": self.settings["browser_display"],
            "code_editor": self.settings["code_editor"],
            "helper_editor": self.settings["helper_editor"],
            "template_code_preview": self.settings.get("template_code_preview", {
                "font_family": "Courier New",
                "font_size": 12,
                "text_color": "#000000",
                "background_color": "#FFFFFF"
            }),
            "data_files": self.settings.get("data_files", {
                "font_family": "Courier New",
                "font_size": 12,
                "text_color": "#FFFF00",  # Yellow
                "background_color": "#000066"  # Dark blue
            })
        }
        
        # Get the themes directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        themes_dir = os.path.join(current_dir, "themes", "main_app")
        os.makedirs(themes_dir, exist_ok=True)
        
        # Create filename from theme name
        filename = f"{theme_name.lower().replace(' ', '_')}_app.json"
        file_path = os.path.join(themes_dir, filename)
        
        try:
            with open(file_path, 'w') as f:
                json.dump(theme, f, indent=4)
            return True, f"Theme '{theme_name}' saved successfully!"
        except Exception as e:
            return False, f"Failed to save theme: {str(e)}"

    def load_app_theme(self, theme_name):
        """Load an app theme from a theme file."""
        # Get the themes directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        themes_dir = os.path.join(current_dir, "themes", "main_app")
        
        # Create filename from theme name
        filename = f"{theme_name.lower().replace(' ', '_')}_app.json"
        file_path = os.path.join(themes_dir, filename)
        
        try:
            with open(file_path, 'r') as f:
                theme = json.load(f)
                
            # Update settings with theme values
            for section in ["browser_display", "code_editor", "helper_editor", "data_files"]:
                if section in theme:
                    self.settings[section] = theme[section]
            
            self.save_settings()
            return True, f"Theme '{theme_name}' loaded successfully!"
        except Exception as e:
            return False, f"Failed to load theme: {str(e)}"

    def list_app_themes(self):
        """List all available app themes."""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        themes_dir = os.path.join(current_dir, "themes", "main_app")
        
        try:
            os.makedirs(themes_dir, exist_ok=True)
            theme_files = [f for f in os.listdir(themes_dir) if f.endswith('_app.json')]
            themes = []
            
            for theme_file in theme_files:
                try:
                    with open(os.path.join(themes_dir, theme_file), 'r') as f:
                        theme = json.load(f)
                        themes.append(theme.get('name', theme_file[:-9]))  # Remove '_app.json'
                except:
                    continue
                    
            return themes
        except Exception as e:
            print(f"Error listing themes: {e}")
            return []

    def delete_app_theme(self, theme_name):
        """Delete an app theme file."""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        themes_dir = os.path.join(current_dir, "themes", "main_app")
        
        # Create filename from theme name
        filename = f"{theme_name.lower().replace(' ', '_')}_app.json"
        file_path = os.path.join(themes_dir, filename)
        
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                return True, f"Theme '{theme_name}' deleted successfully!"
            else:
                return False, f"Theme '{theme_name}' not found!"
        except Exception as e:
            return False, f"Failed to delete theme: {str(e)}"

    def get_app_theme_preview(self, theme_name):
        """Get preview of theme colors"""
        try:
            # Load current settings from settings.json
            with open(self.settings_file, 'r') as f:
                theme_data = json.load(f)
            return True, theme_data
        except Exception as e:
            return False, f"Error loading theme: {str(e)}"

    def rename_app_theme(self, old_name, new_name):
        """Rename an app theme file."""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        themes_dir = os.path.join(current_dir, "themes", "main_app")
        
        # Create filenames from theme names
        old_filename = f"{old_name.lower().replace(' ', '_')}_app.json"
        new_filename = f"{new_name.lower().replace(' ', '_')}_app.json"
        old_path = os.path.join(themes_dir, old_filename)
        new_path = os.path.join(themes_dir, new_filename)
        
        try:
            # Check if new name already exists
            if os.path.exists(new_path):
                return False, f"A theme with name '{new_name}' already exists!"
                
            # Read the old theme file
            with open(old_path, 'r') as f:
                theme = json.load(f)
                
            # Update the theme name in the data
            theme['name'] = new_name
            
            # Write to new file
            with open(new_path, 'w') as f:
                json.dump(theme, f, indent=4)
                
            # Delete old file
            os.remove(old_path)
            
            return True, f"Theme renamed from '{old_name}' to '{new_name}' successfully!"
        except Exception as e:
            return False, f"Failed to rename theme: {str(e)}" 