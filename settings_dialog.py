from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                            QComboBox, QSpinBox, QPushButton, QColorDialog,
                            QGroupBox, QFormLayout, QScrollArea, QWidget,
                            QGridLayout, QFileDialog, QMessageBox, QLineEdit)
from PyQt6.QtGui import QFont, QFontDatabase, QColor
from PyQt6.QtCore import Qt
import json
import os

class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Settings")
        self.setMinimumWidth(1000)
        self.setMinimumHeight(700)
        
        # Create main layout
        layout = QVBoxLayout(self)
        layout.setSpacing(5)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Create scroll area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setSpacing(5)
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        
        # Get system fonts
        system_fonts = QFontDatabase.families()
        
        # Create grid layout for settings groups
        settings_grid = QGridLayout()
        settings_grid.setSpacing(10)
        settings_grid.setVerticalSpacing(5)
        
        # First Column - Code Editor, Helper Editor, and Code Templates stacked
        first_column = QVBoxLayout()
        first_column.setSpacing(10)
        
        # Code Editor Settings
        code_group = QGroupBox("Code Editor")
        code_layout = QFormLayout()
        code_layout.setSpacing(5)
        code_layout.setContentsMargins(5, 5, 5, 5)
        self.code_font_family = QComboBox()
        self.code_font_family.addItems(system_fonts)
        code_layout.addRow("Font:", self.code_font_family)
        self.code_font_size = QSpinBox()
        self.code_font_size.setRange(8, 72)
        self.code_font_size.setValue(12)
        code_layout.addRow("Size:", self.code_font_size)
        self.code_text_color = QPushButton("Choose Color")
        self.code_text_color.clicked.connect(lambda: self.choose_color("code_text"))
        code_layout.addRow("Text:", self.code_text_color)
        self.code_bg_color = QPushButton("Choose Color")
        self.code_bg_color.clicked.connect(lambda: self.choose_color("code_bg"))
        code_layout.addRow("Background:", self.code_bg_color)
        code_group.setLayout(code_layout)
        first_column.addWidget(code_group)
        
        # Helper Editor Settings
        helper_group = QGroupBox("Helper Editor")
        helper_layout = QFormLayout()
        helper_layout.setSpacing(5)
        helper_layout.setContentsMargins(5, 5, 5, 5)
        self.helper_font_family = QComboBox()
        self.helper_font_family.addItems(system_fonts)
        helper_layout.addRow("Font:", self.helper_font_family)
        self.helper_font_size = QSpinBox()
        self.helper_font_size.setRange(8, 72)
        self.helper_font_size.setValue(12)
        helper_layout.addRow("Size:", self.helper_font_size)
        self.helper_text_color = QPushButton("Choose Color")
        self.helper_text_color.clicked.connect(lambda: self.choose_color("helper_text"))
        helper_layout.addRow("Text:", self.helper_text_color)
        self.helper_bg_color = QPushButton("Choose Color")
        self.helper_bg_color.clicked.connect(lambda: self.choose_color("helper_bg"))
        helper_layout.addRow("Background:", self.helper_bg_color)
        helper_group.setLayout(helper_layout)
        first_column.addWidget(helper_group)
        
        # Code Templates Editor Settings
        templates_group = QGroupBox("Code Templates Editor")
        templates_layout = QFormLayout()
        templates_layout.setSpacing(5)
        templates_layout.setContentsMargins(5, 5, 5, 5)
        self.templates_font_family = QComboBox()
        self.templates_font_family.addItems(system_fonts)
        templates_layout.addRow("Font:", self.templates_font_family)
        self.templates_font_size = QSpinBox()
        self.templates_font_size.setRange(8, 72)
        self.templates_font_size.setValue(12)
        templates_layout.addRow("Size:", self.templates_font_size)
        self.templates_text_color = QPushButton("Choose Color")
        self.templates_text_color.clicked.connect(lambda: self.choose_color("templates_text"))
        templates_layout.addRow("Text:", self.templates_text_color)
        self.templates_bg_color = QPushButton("Choose Color")
        self.templates_bg_color.clicked.connect(lambda: self.choose_color("templates_bg"))
        templates_layout.addRow("Background:", self.templates_bg_color)
        templates_group.setLayout(templates_layout)
        first_column.addWidget(templates_group)
        
        # Second Column - Project & File Browser, Data Files, and Tutorial Password
        second_column = QVBoxLayout()
        second_column.setSpacing(10)
        
        # Browser Display Settings
        browser_group = QGroupBox("Project & File Browser Display")
        browser_layout = QFormLayout()
        browser_layout.setSpacing(5)
        browser_layout.setContentsMargins(5, 5, 5, 5)
        self.browser_font_family = QComboBox()
        self.browser_font_family.addItems(system_fonts)
        browser_layout.addRow("Font:", self.browser_font_family)
        self.browser_font_size = QSpinBox()
        self.browser_font_size.setRange(8, 72)
        self.browser_font_size.setValue(12)
        browser_layout.addRow("Size:", self.browser_font_size)
        self.browser_text_color = QPushButton("Choose Color")
        self.browser_text_color.clicked.connect(lambda: self.choose_color("browser_text"))
        browser_layout.addRow("Text:", self.browser_text_color)
        self.browser_bg_color = QPushButton("Choose Color")
        self.browser_bg_color.clicked.connect(lambda: self.choose_color("browser_bg"))
        browser_layout.addRow("Background:", self.browser_bg_color)
        browser_group.setLayout(browser_layout)
        second_column.addWidget(browser_group)
        
        # Data Files Settings
        data_files_group = QGroupBox("Data Files Editor")
        data_files_layout = QFormLayout()
        data_files_layout.setSpacing(5)
        data_files_layout.setContentsMargins(5, 5, 5, 5)
        self.data_files_font_family = QComboBox()
        self.data_files_font_family.addItems(system_fonts)
        data_files_layout.addRow("Font:", self.data_files_font_family)
        self.data_files_font_size = QSpinBox()
        self.data_files_font_size.setRange(8, 72)
        self.data_files_font_size.setValue(12)
        data_files_layout.addRow("Size:", self.data_files_font_size)
        self.data_files_text_color = QPushButton("Choose Color")
        self.data_files_text_color.clicked.connect(lambda: self.choose_color("data_files_text"))
        data_files_layout.addRow("Text:", self.data_files_text_color)
        self.data_files_bg_color = QPushButton("Choose Color")
        self.data_files_bg_color.clicked.connect(lambda: self.choose_color("data_files_bg"))
        data_files_layout.addRow("Background:", self.data_files_bg_color)
        data_files_group.setLayout(data_files_layout)
        second_column.addWidget(data_files_group)
        
        # Tutorial password section
        password_group = QGroupBox("Tutorial Editor Password")
        password_layout = QVBoxLayout()
        password_layout.setSpacing(5)
        password_layout.setContentsMargins(5, 5, 5, 5)
        password_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        self.tutorial_password = QLineEdit()
        self.tutorial_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.tutorial_password.setStyleSheet("""
            QLineEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        self.tutorial_password.setReadOnly(True)
        self.tutorial_password.setPlaceholderText("(Password Protected)")
        password_layout.addWidget(self.tutorial_password)
        
        # Add a change password button
        self.change_password_button = QPushButton("Change Password")
        self.change_password_button.clicked.connect(self.change_tutorial_password)
        password_layout.addWidget(self.change_password_button)
        
        # Add stretch to push everything to the top
        password_layout.addStretch()
        
        password_group.setLayout(password_layout)
        second_column.addWidget(password_group)
        
        # Third Column - Syntax Highlighting and App Theme
        third_column = QVBoxLayout()
        third_column.setSpacing(10)
        
        # Syntax Highlighting Settings
        syntax_group = QGroupBox("Syntax Highlighting")
        syntax_layout = QVBoxLayout()
        syntax_layout.setSpacing(5)
        syntax_layout.setContentsMargins(5, 5, 5, 5)
        syntax_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        # Create a grid layout for syntax highlighting colors
        syntax_grid = QGridLayout()
        syntax_grid.setSpacing(5)
        syntax_grid.setColumnStretch(0, 0)  # Don't stretch the label column
        syntax_grid.setColumnStretch(1, 1)  # Stretch the button column
        
        # Add color buttons in a single column (7 rows, 1 column)
        color_buttons = [
            ("Keywords", "keywords"),
            ("Strings", "strings"),
            ("Numbers", "numbers"),
            ("Comments", "comments"),
            ("Operators", "operators"),
            ("Functions", "functions"),
            ("Punctuation", "punctuation")
        ]
        
        for i, (label, color_type) in enumerate(color_buttons):
            label_widget = QLabel(label + ":")
            label_widget.setAlignment(Qt.AlignmentFlag.AlignLeft)
            button = QPushButton("Choose Color")
            button.clicked.connect(lambda checked, t=color_type: self.choose_color(t))
            setattr(self, f"{color_type}_color", button)
            syntax_grid.addWidget(label_widget, i, 0)
            syntax_grid.addWidget(button, i, 1)
        
        syntax_layout.addLayout(syntax_grid)
        
        # Add theme controls
        theme_label = QLabel("Theme:")
        theme_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        syntax_layout.addWidget(theme_label)
        
        self.theme_name_input = QLineEdit()
        self.theme_name_input.setPlaceholderText("Enter theme name")
        syntax_layout.addWidget(self.theme_name_input)
        
        # Theme buttons
        self.save_theme_button = QPushButton("Save Theme")
        self.save_theme_button.clicked.connect(self.save_theme)
        syntax_layout.addWidget(self.save_theme_button)
        
        self.load_theme_button = QPushButton("Load Theme")
        self.load_theme_button.clicked.connect(self.load_theme)
        syntax_layout.addWidget(self.load_theme_button)
        
        # Add rename and delete buttons for syntax highlighting themes
        self.rename_theme_button = QPushButton("Rename Theme")
        self.rename_theme_button.clicked.connect(self.rename_theme)
        syntax_layout.addWidget(self.rename_theme_button)
        
        self.delete_theme_button = QPushButton("Delete Theme")
        self.delete_theme_button.clicked.connect(self.delete_theme)
        syntax_layout.addWidget(self.delete_theme_button)
        
        # Add stretch to push everything to the top
        syntax_layout.addStretch()
        
        syntax_group.setLayout(syntax_layout)
        third_column.addWidget(syntax_group)
        
        # App Theme Settings
        app_theme_group = QGroupBox("Editors Theme")
        app_theme_layout = QVBoxLayout()
        app_theme_layout.setSpacing(5)
        app_theme_layout.setContentsMargins(5, 5, 5, 5)
        app_theme_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        # Theme name input
        theme_label = QLabel("Theme:")
        theme_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        app_theme_layout.addWidget(theme_label)
        
        self.app_theme_name_input = QLineEdit()
        self.app_theme_name_input.setPlaceholderText("Enter editors theme name")
        app_theme_layout.addWidget(self.app_theme_name_input)
        
        # Theme buttons stacked vertically
        self.save_app_theme_button = QPushButton("Save Editors Theme")
        self.save_app_theme_button.clicked.connect(self.save_app_theme)
        app_theme_layout.addWidget(self.save_app_theme_button)
        
        self.load_app_theme_button = QPushButton("Load Editors Theme")
        self.load_app_theme_button.clicked.connect(self.load_app_theme)
        app_theme_layout.addWidget(self.load_app_theme_button)
        
        self.preview_app_theme_button = QPushButton("Preview Theme")
        self.preview_app_theme_button.clicked.connect(self.preview_app_theme)
        app_theme_layout.addWidget(self.preview_app_theme_button)
        
        self.rename_app_theme_button = QPushButton("Rename Theme")
        self.rename_app_theme_button.clicked.connect(self.rename_app_theme)
        app_theme_layout.addWidget(self.rename_app_theme_button)
        
        self.delete_app_theme_button = QPushButton("Delete Theme")
        self.delete_app_theme_button.clicked.connect(self.delete_app_theme)
        app_theme_layout.addWidget(self.delete_app_theme_button)
        
        # Add stretch to push everything to the top
        app_theme_layout.addStretch()
        
        app_theme_group.setLayout(app_theme_layout)
        third_column.addWidget(app_theme_group)
        
        # Add columns to the grid
        settings_grid.addLayout(first_column, 0, 0)
        settings_grid.addLayout(second_column, 0, 1)
        settings_grid.addLayout(third_column, 0, 2)
        
        # Add the grid to the scroll layout
        scroll_layout.addLayout(settings_grid)
        
        # Add buttons at the bottom
        button_layout = QHBoxLayout()
        button_layout.setSpacing(5)
        self.ok_button = QPushButton("OK")
        self.ok_button.clicked.connect(self.accept)
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.ok_button)
        button_layout.addWidget(self.cancel_button)
        
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)
        layout.addLayout(button_layout)
        
        # Store current colors
        self.current_colors = {}
        
    def choose_color(self, color_type):
        """Open color dialog and update button background."""
        color = QColorDialog.getColor()
        if color.isValid():
            # Get the color in a consistent format
            color_hex = color.name(QColor.NameFormat.HexRgb)
            button = getattr(self, f"{color_type}_color")
            button.setStyleSheet(f"background-color: {color_hex}")
            self.current_colors[color_type] = color_hex
            
            # If this is a syntax highlighting color, update the settings and highlighter
            if color_type in ["keywords", "strings", "numbers", "comments", 
                            "operators", "functions", "punctuation"]:
                # Get the parent window to access the code editor
                parent = self.parent()
                if parent and hasattr(parent, 'code_editor'):
                    # Update the settings manager with the new color
                    if hasattr(parent, 'settings_manager'):
                        settings = parent.settings_manager.get_settings()
                        if 'syntax_highlighting' not in settings:
                            settings['syntax_highlighting'] = {}
                        settings['syntax_highlighting'][color_type] = color_hex
                        parent.settings_manager.set_settings(settings)
                        parent.settings_manager.save_settings()
                        print(f"Updated settings manager with new {color_type} color: {color_hex}")  # Debug print
                    
                    # Update the highlighter
                    if hasattr(parent, 'highlighter'):
                        parent.highlighter.update_highlighting_rules()
                        parent.highlighter.rehighlight()
                        print(f"Updated main editor highlighter with new {color_type} color")  # Debug print
                    
                    # Also update the helper editor highlighter
                    if hasattr(parent, 'helpers_highlighter'):
                        parent.helpers_highlighter.update_highlighting_rules()
                        parent.helpers_highlighter.rehighlight()
                        print(f"Updated helper editor highlighter with new {color_type} color")  # Debug print
            
            # If this is a browser display color, update the settings and apply them
            elif color_type in ["browser_text", "browser_bg"]:
                parent = self.parent()
                if parent and hasattr(parent, 'settings_manager'):
                    settings = parent.settings_manager.get_settings()
                    if 'browser_display' not in settings:
                        settings['browser_display'] = {}
                    settings['browser_display'][color_type.replace('browser_', '')] = color_hex
                    parent.settings_manager.set_settings(settings)
                    parent.settings_manager.save_settings()
                    # Apply the settings immediately
                    parent.apply_settings()
            
    def get_settings(self):
        """Get all settings from the dialog."""
        settings = {
            "browser_display": {  # Renamed from problem_text
                "font_family": self.browser_font_family.currentText(),
                "font_size": self.browser_font_size.value(),
                "text_color": self.current_colors.get("browser_text", "#000000"),
                "background_color": self.current_colors.get("browser_bg", "#FFFFFF")
            },
            "code_editor": {
                "font_family": self.code_font_family.currentText(),
                "font_size": self.code_font_size.value(),
                "text_color": self.current_colors.get("code_text", "#000000"),
                "background_color": self.current_colors.get("code_bg", "#FFFFFF")
            },
            "helper_editor": {
                "font_family": self.helper_font_family.currentText(),
                "font_size": self.helper_font_size.value(),
                "text_color": self.current_colors.get("helper_text", "#000000"),
                "background_color": self.current_colors.get("helper_bg", "#FFFFFF")
            },
            "template_code_preview": {
                "font_family": self.templates_font_family.currentText(),
                "font_size": self.templates_font_size.value(),
                "text_color": self.current_colors.get("templates_text", "#000000"),
                "background_color": self.current_colors.get("templates_bg", "#FFFFFF")
            },
            "data_files": {
                "font_family": self.data_files_font_family.currentText(),
                "font_size": self.data_files_font_size.value(),
                "text_color": self.current_colors.get("data_files_text", "#FFFF00"),
                "background_color": self.current_colors.get("data_files_bg", "#000066")
            },
            "syntax_highlighting": {
                "keywords": self.current_colors.get("keywords", "#569CD6"),
                "strings": self.current_colors.get("strings", "#CE9178"),
                "numbers": self.current_colors.get("numbers", "#E07912"),
                "comments": self.current_colors.get("comments", "#6A9955"),
                "operators": self.current_colors.get("operators", "#DCDCAA"),
                "functions": self.current_colors.get("functions", "#DCDCAA"),
                "punctuation": self.current_colors.get("punctuation", "#D4D4D4")
            }
        }
        
        # Add tutorial password if entered
        password_text = self.tutorial_password.text()
        if password_text:
            settings["tutorial_password"] = password_text
        
        return settings
        
    def set_settings(self, settings):
        """Set all settings in the dialog."""
        # Set browser display settings
        if "browser_display" in settings:
            browser = settings["browser_display"]
            self.browser_font_family.setCurrentText(browser.get("font_family", "Arial"))
            self.browser_font_size.setValue(browser.get("font_size", 12))
            self.browser_text_color.setStyleSheet(f"background-color: {browser.get('text_color', '#000000')}")
            self.browser_bg_color.setStyleSheet(f"background-color: {browser.get('background_color', '#FFFFFF')}")
            self.current_colors["browser_text"] = browser.get("text_color", "#000000")
            self.current_colors["browser_bg"] = browser.get("background_color", "#FFFFFF")
            
        # Set code editor settings
        if "code_editor" in settings:
            code = settings["code_editor"]
            # Find and set the exact font family
            font_family = code.get("font_family", "Courier New")
            index = self.code_font_family.findText(font_family)
            if index >= 0:
                self.code_font_family.setCurrentIndex(index)
            else:
                self.code_font_family.setCurrentText(font_family)
            self.code_font_size.setValue(code.get("font_size", 12))
            self.code_text_color.setStyleSheet(f"background-color: {code.get('text_color', '#000000')}")
            self.code_bg_color.setStyleSheet(f"background-color: {code.get('background_color', '#FFFFFF')}")
            self.current_colors["code_text"] = code.get("text_color", "#000000")
            self.current_colors["code_bg"] = code.get("background_color", "#FFFFFF")
            
        # Set helper editor settings
        if "helper_editor" in settings:
            helper = settings["helper_editor"]
            # Find and set the exact font family
            font_family = helper.get("font_family", "Courier New")
            index = self.helper_font_family.findText(font_family)
            if index >= 0:
                self.helper_font_family.setCurrentIndex(index)
            else:
                self.helper_font_family.setCurrentText(font_family)
            self.helper_font_size.setValue(helper.get("font_size", 12))
            self.helper_text_color.setStyleSheet(f"background-color: {helper.get('text_color', '#000000')}")
            self.helper_bg_color.setStyleSheet(f"background-color: {helper.get('background_color', '#FFFFFF')}")
            self.current_colors["helper_text"] = helper.get("text_color", "#000000")
            self.current_colors["helper_bg"] = helper.get("background_color", "#FFFFFF")
            
        # Set templates editor settings
        if "template_code_preview" in settings:
            templates = settings["template_code_preview"]
            # Find and set the exact font family
            font_family = templates.get("font_family", "Courier New")
            index = self.templates_font_family.findText(font_family)
            if index >= 0:
                self.templates_font_family.setCurrentIndex(index)
            else:
                self.templates_font_family.setCurrentText(font_family)
            self.templates_font_size.setValue(templates.get("font_size", 12))
            self.templates_text_color.setStyleSheet(f"background-color: {templates.get('text_color', '#000000')}")
            self.templates_bg_color.setStyleSheet(f"background-color: {templates.get('background_color', '#FFFFFF')}")
            self.current_colors["templates_text"] = templates.get("text_color", "#000000")
            self.current_colors["templates_bg"] = templates.get("background_color", "#FFFFFF")
            
        # Set data files settings
        if "data_files" in settings:
            data_files = settings["data_files"]
            # Find and set the exact font family
            font_family = data_files.get("font_family", "Courier New")
            index = self.data_files_font_family.findText(font_family)
            if index >= 0:
                self.data_files_font_family.setCurrentIndex(index)
            else:
                self.data_files_font_family.setCurrentText(font_family)
            self.data_files_font_size.setValue(data_files.get("font_size", 12))
            self.data_files_text_color.setStyleSheet(f"background-color: {data_files.get('text_color', '#FFFF00')}")
            self.data_files_bg_color.setStyleSheet(f"background-color: {data_files.get('background_color', '#000066')}")
            self.current_colors["data_files_text"] = data_files.get("text_color", "#FFFF00")
            self.current_colors["data_files_bg"] = data_files.get("background_color", "#000066")
            
        # Set syntax highlighting settings
        if "syntax_highlighting" in settings:
            syntax = settings["syntax_highlighting"]
            for element in ["keywords", "strings", "numbers", "comments", 
                          "operators", "functions", "punctuation"]:
                if element in syntax:  # Only process elements that exist in the settings
                    color = syntax.get(element, "#000000")
                    button = getattr(self, f"{element}_color")
                    button.setStyleSheet(f"background-color: {color}")
                    self.current_colors[element] = color

        # Set tutorial password
        if "tutorial_password" in settings:
            self.tutorial_password.setText(settings["tutorial_password"])

    def save_theme(self):
        """Save the current syntax highlighting colors to a theme file."""
        theme_name = self.theme_name_input.text().strip()
        if not theme_name:
            QMessageBox.warning(self, "Warning", "Please enter a theme name")
            return
            
        theme = {
            "name": theme_name,
            "colors": {
                "keywords": self.current_colors.get("keywords", "#569CD6"),
                "strings": self.current_colors.get("strings", "#CE9178"),
                "numbers": self.current_colors.get("numbers", "#E07912"),
                "comments": self.current_colors.get("comments", "#6A9955"),
                "operators": self.current_colors.get("operators", "#DCDCAA"),
                "functions": self.current_colors.get("functions", "#DCDCAA"),
                "punctuation": self.current_colors.get("punctuation", "#D4D4D4")
            }
        }
        
        # Get the themes directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        themes_dir = os.path.join(current_dir, "themes", "syntax_highlighting")
        print(f"Creating themes directory at: {themes_dir}")  # Debug print
        
        try:
            os.makedirs(themes_dir, exist_ok=True)
            # Create filename from theme name
            filename = f"{theme_name.lower().replace(' ', '_')}.json"
            file_path = os.path.join(themes_dir, filename)
            print(f"Saving theme to: {file_path}")  # Debug print
            
            with open(file_path, 'w') as f:
                json.dump(theme, f, indent=4)
            QMessageBox.information(self, "Success", f"Theme '{theme_name}' saved successfully!\nLocation: {file_path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save theme: {str(e)}")
                
    def load_theme(self):
        """Load a syntax highlighting theme from a file."""
        # Get the themes directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        themes_dir = os.path.join(current_dir, "themes", "syntax_highlighting")
        print(f"Looking for themes in: {themes_dir}")  # Debug print
        
        try:
            # Create themes directory if it doesn't exist
            os.makedirs(themes_dir, exist_ok=True)
            
            # Get list of theme files
            theme_files = [f for f in os.listdir(themes_dir) if f.endswith('.json')]
            print(f"Found theme files: {theme_files}")  # Debug print
            
            if not theme_files:
                QMessageBox.information(
                    self, 
                    "No Themes Found", 
                    f"No theme files found in {themes_dir}\n\n"
                    "To create a theme:\n"
                    "1. Adjust the syntax highlighting colors\n"
                    "2. Enter a theme name\n"
                    "3. Click 'Save Theme'"
                )
                return
            
            # Create dialog to select theme
            theme_dialog = QDialog(self)
            theme_dialog.setWindowTitle("Select Theme")
            theme_dialog.setModal(True)
            
            layout = QVBoxLayout(theme_dialog)
            
            # Create theme list
            theme_list = QComboBox()
            theme_names = []
            theme_data = {}  # Store theme data for each file
            
            for theme_file in theme_files:
                try:
                    with open(os.path.join(themes_dir, theme_file), 'r') as f:
                        theme = json.load(f)
                        theme_name = theme.get('name', theme_file[:-5])
                        theme_names.append(theme_name)
                        theme_data[theme_name] = theme
                        print(f"Loaded theme '{theme_name}' from {theme_file}")  # Debug print
                except Exception as e:
                    print(f"Error loading theme {theme_file}: {str(e)}")  # Debug print
                    theme_names.append(theme_file[:-5])
            
            theme_list.addItems(theme_names)
            layout.addWidget(theme_list)
            
            # Add buttons
            button_layout = QHBoxLayout()
            load_button = QPushButton("Load")
            cancel_button = QPushButton("Cancel")
            button_layout.addWidget(load_button)
            button_layout.addWidget(cancel_button)
            layout.addLayout(button_layout)
            
            # Connect buttons
            load_button.clicked.connect(theme_dialog.accept)
            cancel_button.clicked.connect(theme_dialog.reject)
            
            if theme_dialog.exec() == QDialog.DialogCode.Accepted:
                selected_theme_name = theme_list.currentText()
                print(f"Selected theme: {selected_theme_name}")  # Debug print
                
                if selected_theme_name in theme_data:
                    theme = theme_data[selected_theme_name]
                    print(f"Applying theme colors: {theme['colors']}")  # Debug print
                    
                    # Update colors in the dialog
                    for element, color in theme['colors'].items():
                        if element in ["keywords", "strings", "numbers", "comments", 
                                     "operators", "functions", "punctuation"]:
                            button = getattr(self, f"{element}_color")
                            button.setStyleSheet(f"background-color: {color}")
                            self.current_colors[element] = color
                            print(f"Set {element} color to {color}")  # Debug print
                    
                    # Get the parent window to access the code editor
                    parent = self.parent()
                    if parent and hasattr(parent, 'code_editor'):
                        # Update the settings manager with the new colors
                        if hasattr(parent, 'settings_manager'):
                            settings = parent.settings_manager.get_settings()
                            if 'syntax_highlighting' not in settings:
                                settings['syntax_highlighting'] = {}
                            settings['syntax_highlighting'].update(theme['colors'])
                            parent.settings_manager.set_settings(settings)
                            parent.settings_manager.save_settings()
                            print("Updated settings manager with new colors")  # Debug print
                        
                        # Update the highlighter
                        if hasattr(parent, 'highlighter'):
                            parent.highlighter.update_highlighting_rules()
                            parent.highlighter.rehighlight()
                            print("Updated main editor highlighter")  # Debug print
                        
                        # Also update the helper editor highlighter
                        if hasattr(parent, 'helpers_highlighter'):
                            parent.helpers_highlighter.update_highlighting_rules()
                            parent.helpers_highlighter.rehighlight()
                            print("Updated helper editor highlighter")  # Debug print
                    
                    QMessageBox.information(self, "Success", f"Theme '{theme['name']}' loaded successfully!")
                else:
                    QMessageBox.critical(self, "Error", f"Could not find theme data for '{selected_theme_name}'")
        except Exception as e:
            print(f"Error in load_theme: {str(e)}")  # Debug print
            QMessageBox.critical(self, "Error", f"Failed to access themes directory: {str(e)}") 

    def change_tutorial_password(self):
        """Change the tutorial password after verifying the current password."""
        # Get the current password from settings or use default
        parent = self.parent()
        if not parent or not hasattr(parent, 'settings_manager'):
            QMessageBox.warning(self, "Error", "Cannot access settings manager")
            return
            
        current_password = parent.settings_manager.settings.get('tutorial_password', 'fragillidae')
        
        # Create a dialog to verify current password and set new one
        dialog = QDialog(self)
        dialog.setWindowTitle("Change Tutorial Password")
        dialog.setMinimumWidth(400)
        
        layout = QVBoxLayout(dialog)
        
        # Current password section
        current_layout = QHBoxLayout()
        current_layout.addWidget(QLabel("Current Password:"))
        current_input = QLineEdit()
        current_input.setEchoMode(QLineEdit.EchoMode.Password)
        current_layout.addWidget(current_input)
        
        # Show/hide current password
        show_current = QPushButton("Show")
        show_current.setCheckable(True)
        def toggle_current(checked):
            if checked:
                current_input.setEchoMode(QLineEdit.EchoMode.Normal)
                show_current.setText("Hide")
            else:
                current_input.setEchoMode(QLineEdit.EchoMode.Password)
                show_current.setText("Show")
        show_current.toggled.connect(toggle_current)
        current_layout.addWidget(show_current)
        
        layout.addLayout(current_layout)
        
        # New password section
        new_layout = QHBoxLayout()
        new_layout.addWidget(QLabel("New Password:"))
        new_input = QLineEdit()
        new_input.setEchoMode(QLineEdit.EchoMode.Password)
        new_layout.addWidget(new_input)
        
        # Show/hide new password
        show_new = QPushButton("Show")
        show_new.setCheckable(True)
        def toggle_new(checked):
            if checked:
                new_input.setEchoMode(QLineEdit.EchoMode.Normal)
                show_new.setText("Hide")
            else:
                new_input.setEchoMode(QLineEdit.EchoMode.Password)
                show_new.setText("Show")
        show_new.toggled.connect(toggle_new)
        new_layout.addWidget(show_new)
        
        layout.addLayout(new_layout)
        
        # Confirm new password section
        confirm_layout = QHBoxLayout()
        confirm_layout.addWidget(QLabel("Confirm Password:"))
        confirm_input = QLineEdit()
        confirm_input.setEchoMode(QLineEdit.EchoMode.Password)
        confirm_layout.addWidget(confirm_input)
        
        # Show/hide confirm password
        show_confirm = QPushButton("Show")
        show_confirm.setCheckable(True)
        def toggle_confirm(checked):
            if checked:
                confirm_input.setEchoMode(QLineEdit.EchoMode.Normal)
                show_confirm.setText("Hide")
            else:
                confirm_input.setEchoMode(QLineEdit.EchoMode.Password)
                show_confirm.setText("Show")
        show_confirm.toggled.connect(toggle_confirm)
        confirm_layout.addWidget(show_confirm)
        
        layout.addLayout(confirm_layout)
        
        # Buttons
        buttons = QHBoxLayout()
        ok_button = QPushButton("OK")
        cancel_button = QPushButton("Cancel")
        buttons.addWidget(ok_button)
        buttons.addWidget(cancel_button)
        
        layout.addLayout(buttons)
        
        # Connect buttons
        ok_button.clicked.connect(dialog.accept)
        cancel_button.clicked.connect(dialog.reject)
        
        # Show dialog and process result
        if dialog.exec() == QDialog.DialogCode.Accepted:
            # Verify current password
            if current_input.text() != current_password:
                QMessageBox.warning(self, "Error", "Current password is incorrect")
                return
                
            # Verify new password and confirmation match
            if new_input.text() != confirm_input.text():
                QMessageBox.warning(self, "Error", "New password and confirmation do not match")
                return
                
            # Verify new password is not empty
            if not new_input.text():
                QMessageBox.warning(self, "Error", "New password cannot be empty")
                return
                
            # Update the password field
            self.tutorial_password.setText(new_input.text())
            
            # Save the new password to settings immediately
            new_password = new_input.text()
            parent.settings_manager.settings['tutorial_password'] = new_password
            parent.settings_manager.save_settings()
            
            QMessageBox.information(self, "Success", "Password changed successfully")

    def save_app_theme(self):
        """Save the current app theme to a theme file."""
        theme_name = self.app_theme_name_input.text().strip()
        if not theme_name:
            QMessageBox.warning(self, "Warning", "Please enter a theme name")
            return
            
        parent = self.parent()
        if parent and hasattr(parent, 'settings_manager'):
            success, message = parent.settings_manager.save_app_theme(theme_name)
            if success:
                QMessageBox.information(self, "Success", message)
            else:
                QMessageBox.critical(self, "Error", message)

    def load_app_theme(self):
        """Load an app theme from a theme file."""
        parent = self.parent()
        if not parent or not hasattr(parent, 'settings_manager'):
            QMessageBox.warning(self, "Error", "Cannot access settings manager")
            return
            
        # Get list of available themes
        themes = parent.settings_manager.list_app_themes()
        
        if not themes:
            QMessageBox.information(
                self, 
                "No Themes Found", 
                "No app theme files found.\n\n"
                "To create a theme:\n"
                "1. Adjust the editor colors and settings\n"
                "2. Enter a theme name\n"
                "3. Click 'Save App Theme'"
            )
            return
        
        # Create dialog to select theme
        theme_dialog = QDialog(self)
        theme_dialog.setWindowTitle("Select App Theme")
        theme_dialog.setModal(True)
        
        layout = QVBoxLayout(theme_dialog)
        
        # Create theme list
        theme_list = QComboBox()
        theme_list.addItems(themes)
        layout.addWidget(theme_list)
        
        # Add buttons
        button_layout = QHBoxLayout()
        load_button = QPushButton("Load")
        cancel_button = QPushButton("Cancel")
        button_layout.addWidget(load_button)
        button_layout.addWidget(cancel_button)
        layout.addLayout(button_layout)
        
        # Connect buttons
        load_button.clicked.connect(theme_dialog.accept)
        cancel_button.clicked.connect(theme_dialog.reject)
        
        if theme_dialog.exec() == QDialog.DialogCode.Accepted:
            selected_theme = theme_list.currentText()
            success, message = parent.settings_manager.load_app_theme(selected_theme)
            
            if success:
                # Update the dialog with new settings
                self.set_settings(parent.settings_manager.get_settings())
                # Apply the settings to the main window
                parent.apply_settings()
                QMessageBox.information(self, "Success", message)
            else:
                QMessageBox.critical(self, "Error", message) 

    def preview_app_theme(self):
        """Preview an app theme without applying it."""
        parent = self.parent()
        if not parent or not hasattr(parent, 'settings_manager'):
            QMessageBox.warning(self, "Error", "Cannot access settings manager")
            return
            
        # Get list of available themes
        themes = parent.settings_manager.list_app_themes()
        
        if not themes:
            QMessageBox.information(
                self, 
                "No Themes Found", 
                "No app theme files found.\n\n"
                "To create a theme:\n"
                "1. Adjust the editor colors and settings\n"
                "2. Enter a theme name\n"
                "3. Click 'Save App Theme'"
            )
            return
        
        # Create dialog to select theme
        theme_dialog = QDialog(self)
        theme_dialog.setWindowTitle("Preview App Theme")
        theme_dialog.setModal(True)
        theme_dialog.setMinimumWidth(400)
        
        layout = QVBoxLayout(theme_dialog)
        
        # Create theme list
        theme_list = QComboBox()
        theme_list.addItems(themes)
        layout.addWidget(theme_list)
        
        # Add preview section
        preview_group = QGroupBox("Theme Preview")
        preview_layout = QFormLayout()
        
        # Create preview widgets
        preview_widgets = {
            "browser_display": QLabel("Sample Text"),
            "code_editor": QLabel("Sample Code"),
            "helper_editor": QLabel("Sample Helper"),
            "data_files": QLabel("Sample Data")
        }
        
        for name, widget in preview_widgets.items():
            preview_layout.addRow(name.replace("_", " ").title() + ":", widget)
        
        preview_group.setLayout(preview_layout)
        layout.addWidget(preview_group)
        
        # Add buttons
        button_layout = QHBoxLayout()
        preview_button = QPushButton("Preview")
        close_button = QPushButton("Close")
        button_layout.addWidget(preview_button)
        button_layout.addWidget(close_button)
        layout.addLayout(button_layout)
        
        # Connect buttons
        preview_button.clicked.connect(theme_dialog.accept)
        close_button.clicked.connect(theme_dialog.reject)
        
        # Function to update preview
        def update_preview():
            selected_theme = theme_list.currentText()
            success, theme_data = parent.settings_manager.get_app_theme_preview(selected_theme)
            
            if success:
                # Apply theme colors to preview widgets
                for name, widget in preview_widgets.items():
                    if name in theme_data:
                        settings = theme_data[name]
                        widget.setStyleSheet(f"""
                            QLabel {{
                                color: {settings['text_color']};
                                background-color: {settings['background_color']};
                                padding: 5px;
                                border: 1px solid #666;
                            }}
                        """)
                        font = QFont(settings['font_family'], settings['font_size'])
                        widget.setFont(font)
            else:
                QMessageBox.critical(theme_dialog, "Error", theme_data)
        
        # Connect theme selection to preview update
        theme_list.currentTextChanged.connect(update_preview)
        
        # Show initial preview
        update_preview()
        
        if theme_dialog.exec() == QDialog.DialogCode.Accepted:
            selected_theme = theme_list.currentText()
            success, theme_data = parent.settings_manager.get_app_theme_preview(selected_theme)
            
            if success:
                # Update the dialog with theme values
                self.set_settings(theme_data)
                QMessageBox.information(self, "Success", f"Previewing theme: {selected_theme}")
            else:
                QMessageBox.critical(self, "Error", theme_data)

    def delete_app_theme(self):
        """Delete an app theme."""
        parent = self.parent()
        if not parent or not hasattr(parent, 'settings_manager'):
            QMessageBox.warning(self, "Error", "Cannot access settings manager")
            return
            
        # Get list of available themes
        themes = parent.settings_manager.list_app_themes()
        
        if not themes:
            QMessageBox.information(self, "No Themes", "No app themes available to delete.")
            return
        
        # Create dialog to select theme
        theme_dialog = QDialog(self)
        theme_dialog.setWindowTitle("Delete App Theme")
        theme_dialog.setModal(True)
        
        layout = QVBoxLayout(theme_dialog)
        
        # Create theme list
        theme_list = QComboBox()
        theme_list.addItems(themes)
        layout.addWidget(theme_list)
        
        # Add warning label
        warning_label = QLabel("Warning: This action cannot be undone!")
        warning_label.setStyleSheet("color: red;")
        layout.addWidget(warning_label)
        
        # Add buttons
        button_layout = QHBoxLayout()
        delete_button = QPushButton("Delete")
        cancel_button = QPushButton("Cancel")
        button_layout.addWidget(delete_button)
        button_layout.addWidget(cancel_button)
        layout.addLayout(button_layout)
        
        # Connect buttons
        delete_button.clicked.connect(theme_dialog.accept)
        cancel_button.clicked.connect(theme_dialog.reject)
        
        if theme_dialog.exec() == QDialog.DialogCode.Accepted:
            selected_theme = theme_list.currentText()
            
            # Confirm deletion
            reply = QMessageBox.question(
                self,
                "Confirm Deletion",
                f"Are you sure you want to delete the theme '{selected_theme}'?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                success, message = parent.settings_manager.delete_app_theme(selected_theme)
                if success:
                    QMessageBox.information(self, "Success", message)
                else:
                    QMessageBox.critical(self, "Error", message) 

    def rename_app_theme(self):
        """Rename an app theme."""
        parent = self.parent()
        if not parent or not hasattr(parent, 'settings_manager'):
            QMessageBox.warning(self, "Error", "Cannot access settings manager")
            return
            
        # Get list of available themes
        themes = parent.settings_manager.list_app_themes()
        
        if not themes:
            QMessageBox.information(self, "No Themes", "No app themes available to rename.")
            return
        
        # Create dialog to select theme
        theme_dialog = QDialog(self)
        theme_dialog.setWindowTitle("Rename App Theme")
        theme_dialog.setModal(True)
        
        layout = QVBoxLayout(theme_dialog)
        
        # Create theme list
        theme_list = QComboBox()
        theme_list.addItems(themes)
        layout.addWidget(theme_list)
        
        # Add new name input
        new_name_layout = QHBoxLayout()
        new_name_layout.addWidget(QLabel("New Name:"))
        new_name_input = QLineEdit()
        new_name_layout.addWidget(new_name_input)
        layout.addLayout(new_name_layout)
        
        # Add buttons
        button_layout = QHBoxLayout()
        rename_button = QPushButton("Rename")
        cancel_button = QPushButton("Cancel")
        button_layout.addWidget(rename_button)
        button_layout.addWidget(cancel_button)
        layout.addLayout(button_layout)
        
        # Connect buttons
        rename_button.clicked.connect(theme_dialog.accept)
        cancel_button.clicked.connect(theme_dialog.reject)
        
        if theme_dialog.exec() == QDialog.DialogCode.Accepted:
            old_name = theme_list.currentText()
            new_name = new_name_input.text().strip()
            
            if not new_name:
                QMessageBox.warning(self, "Error", "Please enter a new theme name")
                return
                
            if new_name == old_name:
                QMessageBox.warning(self, "Error", "New name must be different from the current name")
                return
            
            success, message = parent.settings_manager.rename_app_theme(old_name, new_name)
            if success:
                QMessageBox.information(self, "Success", message)
            else:
                QMessageBox.critical(self, "Error", message) 

    def rename_theme(self):
        """Rename a syntax highlighting theme."""
        # Get the themes directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        themes_dir = os.path.join(current_dir, "themes", "syntax_highlighting")
        
        try:
            # Create themes directory if it doesn't exist
            os.makedirs(themes_dir, exist_ok=True)
            
            # Get list of theme files
            theme_files = [f for f in os.listdir(themes_dir) if f.endswith('.json')]
            
            if not theme_files:
                QMessageBox.information(self, "No Themes", "No syntax highlighting themes available to rename.")
                return
            
            # Create dialog to select theme
            theme_dialog = QDialog(self)
            theme_dialog.setWindowTitle("Rename Syntax Highlighting Theme")
            theme_dialog.setModal(True)
            
            layout = QVBoxLayout(theme_dialog)
            
            # Create theme list
            theme_list = QComboBox()
            theme_names = []
            theme_data = {}
            
            for theme_file in theme_files:
                try:
                    with open(os.path.join(themes_dir, theme_file), 'r') as f:
                        theme = json.load(f)
                        theme_name = theme.get('name', theme_file[:-5])
                        theme_names.append(theme_name)
                        theme_data[theme_name] = theme
                except Exception as e:
                    print(f"Error loading theme {theme_file}: {str(e)}")
                    theme_names.append(theme_file[:-5])
            
            theme_list.addItems(theme_names)
            layout.addWidget(theme_list)
            
            # Add new name input
            new_name_label = QLabel("New Theme Name:")
            layout.addWidget(new_name_label)
            
            new_name_input = QLineEdit()
            layout.addWidget(new_name_input)
            
            # Add buttons
            button_layout = QHBoxLayout()
            rename_button = QPushButton("Rename")
            cancel_button = QPushButton("Cancel")
            button_layout.addWidget(rename_button)
            button_layout.addWidget(cancel_button)
            layout.addLayout(button_layout)
            
            # Connect buttons
            rename_button.clicked.connect(theme_dialog.accept)
            cancel_button.clicked.connect(theme_dialog.reject)
            
            if theme_dialog.exec() == QDialog.DialogCode.Accepted:
                selected_theme_name = theme_list.currentText()
                new_theme_name = new_name_input.text().strip()
                
                if not new_theme_name:
                    QMessageBox.warning(self, "Warning", "Please enter a new theme name")
                    return
                
                if new_theme_name == selected_theme_name:
                    QMessageBox.warning(self, "Warning", "New name must be different from current name")
                    return
                
                # Check if new name already exists
                new_filename = f"{new_theme_name.lower().replace(' ', '_')}.json"
                if os.path.exists(os.path.join(themes_dir, new_filename)):
                    QMessageBox.warning(self, "Warning", f"A theme with name '{new_theme_name}' already exists")
                    return
                
                # Get the old theme data
                old_theme = theme_data[selected_theme_name]
                old_filename = f"{selected_theme_name.lower().replace(' ', '_')}.json"
                
                # Create new theme data with updated name
                new_theme = old_theme.copy()
                new_theme['name'] = new_theme_name
                
                try:
                    # Save new theme file
                    with open(os.path.join(themes_dir, new_filename), 'w') as f:
                        json.dump(new_theme, f, indent=4)
                    
                    # Delete old theme file
                    os.remove(os.path.join(themes_dir, old_filename))
                    
                    QMessageBox.information(self, "Success", f"Theme renamed from '{selected_theme_name}' to '{new_theme_name}'")
                except Exception as e:
                    QMessageBox.critical(self, "Error", f"Failed to rename theme: {str(e)}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to access themes directory: {str(e)}")

    def delete_theme(self):
        """Delete a syntax highlighting theme."""
        # Get the themes directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        themes_dir = os.path.join(current_dir, "themes", "syntax_highlighting")
        
        try:
            # Create themes directory if it doesn't exist
            os.makedirs(themes_dir, exist_ok=True)
            
            # Get list of theme files
            theme_files = [f for f in os.listdir(themes_dir) if f.endswith('.json')]
            
            if not theme_files:
                QMessageBox.information(self, "No Themes", "No syntax highlighting themes available to delete.")
                return
            
            # Create dialog to select theme
            theme_dialog = QDialog(self)
            theme_dialog.setWindowTitle("Delete Syntax Highlighting Theme")
            theme_dialog.setModal(True)
            
            layout = QVBoxLayout(theme_dialog)
            
            # Create theme list
            theme_list = QComboBox()
            theme_names = []
            
            for theme_file in theme_files:
                try:
                    with open(os.path.join(themes_dir, theme_file), 'r') as f:
                        theme = json.load(f)
                        theme_name = theme.get('name', theme_file[:-5])
                        theme_names.append(theme_name)
                except Exception as e:
                    print(f"Error loading theme {theme_file}: {str(e)}")
                    theme_names.append(theme_file[:-5])
            
            theme_list.addItems(theme_names)
            layout.addWidget(theme_list)
            
            # Add warning label
            warning_label = QLabel("Warning: This action cannot be undone!")
            warning_label.setStyleSheet("color: red;")
            layout.addWidget(warning_label)
            
            # Add buttons
            button_layout = QHBoxLayout()
            delete_button = QPushButton("Delete")
            cancel_button = QPushButton("Cancel")
            button_layout.addWidget(delete_button)
            button_layout.addWidget(cancel_button)
            layout.addLayout(button_layout)
            
            # Connect buttons
            delete_button.clicked.connect(theme_dialog.accept)
            cancel_button.clicked.connect(theme_dialog.reject)
            
            if theme_dialog.exec() == QDialog.DialogCode.Accepted:
                selected_theme_name = theme_list.currentText()
                filename = f"{selected_theme_name.lower().replace(' ', '_')}.json"
                
                try:
                    # Delete the theme file
                    os.remove(os.path.join(themes_dir, filename))
                    QMessageBox.information(self, "Success", f"Theme '{selected_theme_name}' deleted successfully")
                except Exception as e:
                    QMessageBox.critical(self, "Error", f"Failed to delete theme: {str(e)}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to access themes directory: {str(e)}") 