# PyDE Technical Documentation

This document provides detailed technical information about the PyDE codebase and how to use it as a template for creating other IDEs.

## Table of Contents
1. [Architecture Overview](#architecture-overview)
2. [Core Components](#core-components)
3. [UI Components](#ui-components)
4. [Settings Management](#settings-management)
5. [Template System](#template-system)
6. [Tutorial System](#tutorial-system)
7. [Data File Management](#data-file-management)
8. [Helper Files System](#helper-files-system)
9. [Code Quality Integration](#code-quality-integration)
10. [Search & Replace System](#search--replace-system)
11. [Development Guidelines](#development-guidelines)

## Architecture Overview

### Core Components

1. **Main Window (`pyde.py`)**
   - Central application window
   - Manages all UI components and user interactions
   - Handles project and file management
   - Coordinates between different components
   - Manages code linting and formatting

2. **Settings Management (`settings_manager.py`)**
   - Manages application settings
   - Handles persistence of user preferences
   - Provides settings access to all components

3. **UI Components (`ui/`)**
   - Modular UI components
   - Each component is self-contained and reusable
   - Follows PyQt6 widget patterns
   - Code editor with linting and formatting support
   - Search widget with find/replace functionality

4. **Template System**
   - Manages code templates
   - Supports both default and user templates
   - JSON-based storage

5. **Tutorial System**
   - Interactive tutorial framework
   - JSON-based tutorial content
   - Step-by-step guidance system

6. **Data File Management (`data_files/`)**
   - Comprehensive data file handling
   - Specialized viewers for different file types
   - File validation and error reporting
   - Code template generation
   - File information and statistics
   - Basic file handling with standard library
   - Advanced features with optional dependencies:
     - pandas for CSV analysis
     - jsonschema for JSON validation

## Creating a New IDE

### 1. Project Setup

```python
# Basic project structure
your_ide/
├── main.py              # Main application file
├── settings_manager.py  # Settings management
├── ui/                  # UI components
├── templates/           # Code templates
├── data_files/         # Data file management
└── projects/           # User projects
```

### 2. Core Components Implementation

#### Main Window Class
```python
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        # Initialize managers
        self.settings_manager = SettingsManager()

        # Set up UI
        self.setup_ui()

        # Initialize components
        self.init_components()

    def setup_ui(self):
        # Create main layout
        # Add menu bar
        # Create tab widget
        # Add status bar
        pass

    def init_components(self):
        # Initialize project browser
        # Set up code editor
        # Create terminal
        # Initialize data file management
        pass
```

#### Settings Manager
```python
class SettingsManager:
    def __init__(self):
        self.settings = self.load_settings()

    def load_settings(self):
        # Load settings from file
        pass

    def save_settings(self):
        # Save settings to file
        pass
```

### 3. UI Components

#### Code Editor
```python
class CodeEditor(QPlainTextEdit):
    def __init__(self, settings_manager=None):
        super().__init__()
        self.settings_manager = settings_manager
        self.setup_editor()

    def setup_editor(self):
        # Set up line numbers
        # Configure syntax highlighting
        # Set up auto-indentation
        pass
```

#### File Browser
```python
class FileBrowser(QTreeWidget):
    def __init__(self):
        super().__init__()
        self.setup_browser()

    def setup_browser(self):
        # Configure tree view
        # Set up file system model
        # Add context menu
        pass
```

#### Search Widget
```python
class SearchWidget(QWidget):
    def __init__(self, parent=None, show_replace=False):
        super().__init__(parent)
        self.target_editor = None
        self.current_matches = []
        self.current_match_index = -1
        self.setup_ui(show_replace)

    def setup_ui(self, show_replace):
        # Create search field and controls
        # Add replace field if needed
        # Set up options (case sensitive, whole word, regex)
        # Configure styling and layout
        pass

    def perform_search(self, search_text):
        # Clear previous highlights
        # Search using QTextDocument.find()
        # Handle regex and plain text search
        # Highlight all matches
        # Update match counter
        pass
```

#### Data File Management
```python
class DataFilesManager:
    def __init__(self):
        self.setup_manager()

    def setup_manager(self):
        # Initialize file operations
        # Set up validation
        # Configure file information gathering
        pass

class DataFilesDialog:
    def __init__(self):
        self.setup_dialog()

    def setup_dialog(self):
        # Create specialized viewers
        # Set up file operations
        # Configure information display
        pass
```

### 4. Template System

#### Template Manager
```python
class TemplateManager:
    def __init__(self):
        self.templates_dir = Path("templates")
        self.templates_file = self.templates_dir / "templates.json"

    def load_templates(self):
        # Load templates from JSON
        pass

    def save_template(self, name, template_data):
        # Save template to JSON
        pass
```

### 5. Project Management

#### Project Structure
```
projects/
└── project_name/
    ├── src/
    ├── tests/
    ├── data/           # Data files directory
    └── project.json
```

#### Project Manager
```python
class ProjectManager:
    def __init__(self):
        self.projects_dir = Path("projects")

    def create_project(self, name):
        # Create project directory
        # Initialize project structure
        pass

    def load_project(self, name):
        # Load project settings
        # Set up project environment
        pass
```

## Customization Guide

### 1. Language Support

To add support for a new programming language:

1. Create a new syntax highlighter:
```python
class LanguageHighlighter(SyntaxHighlighter):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_rules()

    def setup_rules(self):
        # Define syntax highlighting rules
        pass
```

2. Add language-specific settings:
```python
# settings_manager.py
LANGUAGE_SETTINGS = {
    'python': {
        'extensions': ['.py'],
        'keywords': ['def', 'class', 'import'],
        'comment': '#'
    },
    'javascript': {
        'extensions': ['.js'],
        'keywords': ['function', 'class', 'import'],
        'comment': '//'
    }
}
```

### 2. Theme Customization

1. Define theme colors:
```python
THEMES = {
    'dark': {
        'background': '#1E1E1E',
        'foreground': '#D4D4D4',
        'selection': '#264F78',
        'line_numbers': '#858585'
    },
    'light': {
        'background': '#FFFFFF',
        'foreground': '#000000',
        'selection': '#ADD6FF',
        'line_numbers': '#858585'
    }
}
```

2. Apply theme:
```python
def apply_theme(self, theme_name):
    theme = THEMES[theme_name]
    self.setStyleSheet(f"""
        QMainWindow {{
            background-color: {theme['background']};
            color: {theme['foreground']};
        }}
    """)
```

### 3. Adding New Features

1. Create new UI component:
```python
class NewFeatureWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        # Create widget layout
        # Add controls
        # Connect signals
        pass
```

2. Integrate with main window:
```python
# In MainWindow class
def setup_new_feature(self):
    self.new_feature = NewFeatureWidget(self)
    self.tab_widget.addTab(self.new_feature, "New Feature")
```

### 4. Data File Management

1. Add new file type support:
```python
class NewFileTypeManager:
    def __init__(self):
        self.setup_manager()

    def setup_manager(self):
        # Initialize file operations
        # Set up validation
        # Configure file information gathering
        pass

class NewFileTypeViewer(QWidget):
    def __init__(self):
        self.setup_viewer()

    def setup_viewer(self):
        # Create specialized viewer
        # Set up file operations
        # Configure information display
        pass
```

2. Add file type templates:
```python
# data_files_templates.py
class DataFilesTemplates:
    @staticmethod
    def get_basic_template(file_path):
        """Basic template using standard library."""
        return f'''# Read file using standard library
def read_file(file_path="{file_path}"):
    """
    Read data from file using standard library.

    Args:
        file_path: Path to the file

    Returns:
        The parsed data
    """
    # Your code here
    pass
'''

    @staticmethod
    def get_advanced_template(file_path):
        """Advanced template using optional dependencies."""
        try:
            import pandas as pd
            return f'''# Read file using pandas
def read_file(file_path="{file_path}"):
    """
    Read data from file using pandas.
    Requires pandas to be installed.

    Args:
        file_path: Path to the file

    Returns:
        pandas.DataFrame: The parsed data
    """
    return pd.read_csv(file_path)
'''
        except ImportError:
            return "Advanced template requires pandas to be installed."
```

### 5. Data File Validation
```python
def validate_file(self, file_path, content):
    try:
        # Basic validation using standard library
        self.validate_content(content)

        # Advanced validation if optional dependencies are available
        try:
            import jsonschema
            self.validate_with_schema(content)
        except ImportError:
            pass  # Skip advanced validation if jsonschema is not available

        return True
    except ValidationError as e:
        self.show_validation_error(str(e))
        return False
```

## Best Practices

1. **Component Design**
   - Keep components modular and self-contained
   - Use signals and slots for communication
   - Follow PyQt6 naming conventions

2. **Settings Management**
   - Use JSON for settings storage
   - Provide default values
   - Validate settings on load

3. **Error Handling**
   - Use try-except blocks for file operations
   - Show user-friendly error messages
   - Log errors for debugging

4. **Performance**
   - Use QThread for long operations
   - Implement lazy loading for large files
   - Cache frequently used data

5. **Testing**
   - Write unit tests for core functionality
   - Test UI components in isolation
   - Use pytest for testing

## Common Patterns

### 1. File Operations
```python
def save_file(self, file_path, content):
    try:
        with open(file_path, 'w') as f:
            f.write(content)
        return True
    except Exception as e:
        self.show_error(f"Failed to save file: {str(e)}")
        return False
```

### 2. Settings Management
```python
def update_setting(self, key, value):
    self.settings[key] = value
    self.save_settings()
    self.apply_settings()
```

### 3. UI Updates
```python
def update_ui(self):
    # Use QTimer for smooth updates
    QTimer.singleShot(0, self.refresh_ui)
```

### 4. Data File Validation
```python
def validate_file(self, file_path, content):
    try:
        # Basic validation using standard library
        self.validate_content(content)

        # Advanced validation if optional dependencies are available
        try:
            import jsonschema
            self.validate_with_schema(content)
        except ImportError:
            pass  # Skip advanced validation if jsonschema is not available

        return True
    except ValidationError as e:
        self.show_validation_error(str(e))
        return False
```

## Troubleshooting

### Common Issues

1. **UI Freezing**
   - Use QThread for long operations
   - Implement progress indicators
   - Break operations into smaller chunks

2. **Memory Leaks**
   - Properly disconnect signals
   - Clear references to large objects
   - Use weak references where appropriate

3. **File System Issues**
   - Check file permissions
   - Handle file locks
   - Implement file backup

4. **Data File Issues**
   - Validate file formats
   - Handle encoding issues
   - Implement proper error reporting
   - Check for optional dependencies:
     ```python
     def check_dependencies(self):
         """Check if optional dependencies are available."""
         try:
             import pandas
             self.has_pandas = True
         except ImportError:
             self.has_pandas = False

         try:
             import jsonschema
             self.has_jsonschema = True
         except ImportError:
             self.has_jsonschema = False
     ```
   - Provide fallback functionality when optional dependencies are not available
   - Show appropriate messages to users about missing features

## Conclusion

This documentation provides a foundation for creating custom IDEs based on the PyDE codebase. The modular architecture allows for easy extension and customization while maintaining a clean and maintainable codebase.

For more information, refer to:
- PyQt6 Documentation
- Python Documentation
- Qt Documentation

## Code Quality Features

### 1. Linting Implementation

The IDE uses Pylint for code analysis and provides visual feedback through the code editor:

```python
class CodeEditor(QPlainTextEdit):
    def __init__(self, parent=None):
        # Initialize error highlighting
        self.error_lines = {}  # Dictionary to store error lines and messages
        self.error_format = QTextCharFormat()
        self.error_format.setBackground(QColor("#4a1f1f"))
        self.error_format.setUnderlineColor(QColor("#ff6b6b"))
        self.error_format.setUnderlineStyle(QTextCharFormat.UnderlineStyle.WaveUnderline)
```

#### Error Display
- Errors are highlighted with red wavy underlines
- Error messages are shown in the status bar on hover
- Right-click shows a custom dialog with error details
- Error highlighting is cleared when issues are fixed

### 2. Code Formatting

The IDE uses Black for code formatting:

```python
def format_code(self):
    """Format the current file using Black."""
    try:
        # Run Black formatter
        result = subprocess.run(
            ["black", self.current_file],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            self.load_file(self.current_file)
            self.statusBar().showMessage("Code formatted successfully", 2000)
        else:
            self.statusBar().showMessage("Formatting failed", 2000)
    except Exception as e:
        self.statusBar().showMessage(f"Formatting error: {str(e)}", 2000)
```

### 3. Configuration

Code quality tools are configured through `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py38']
include = '\.pyi?$'

[tool.pylint.messages_control]
disable = [
    'C0111',  # missing-docstring
    'C0103',  # invalid-name
    'C0303',  # trailing-whitespace
    'C0330',  # bad-continuation
    'C0326',  # bad-whitespace
    'W0311',  # bad-indentation
    'W0603',  # global-statement
    'W0621',  # redefined-outer-name
    'R0903',  # too-few-public-methods
    'R0913',  # too-many-arguments
    'R0914',  # too-many-locals
    'R0022',  # useless-option-value
]
```

### 4. Error Dialog Implementation

```python
class LintErrorDialog(QDialog):
    def __init__(self, error_message, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Lint Error")
        self.setWindowFlags(Qt.WindowType.Tool | Qt.WindowType.FramelessWindowHint)

        # Create layout with error message and close button
        layout = QVBoxLayout(self)
        error_label = QLabel(error_message)
        error_label.setWordWrap(True)
        layout.addWidget(error_label)

        # Style the dialog to match IDE theme
        self.setStyleSheet("""
            QDialog {
                background-color: #2d2d2d;
                color: #ff6b6b;
            }
        """)
```

### 5. Integration with Editor

The code editor integrates linting and formatting through:

1. **Visual Feedback**:
   - Error highlighting
   - Status bar messages
   - Custom error dialog

2. **User Interaction**:
   - Right-click context menu for error details
   - Hover detection for status bar messages
   - Automatic error clearing on save

3. **Performance Considerations**:
   - Linting runs on demand, not continuously
   - Error highlighting is efficient and non-blocking
   - Dialog positioning is optimized for screen space

## Search & Replace System

### 1. Search Widget Architecture

The search functionality is implemented through a reusable `SearchWidget` class that can be attached to any text editor:

```python
class SearchWidget(QWidget):
    """A reusable search and replace widget for text editors."""

    # Signals for communication
    searchRequested = pyqtSignal(str, dict)
    replaceRequested = pyqtSignal(str, str, dict)
    closed = pyqtSignal()

    def __init__(self, parent=None, show_replace=False):
        super().__init__(parent)
        self.target_editor = None
        self.current_matches = []
        self.current_match_index = -1
        self.setup_ui(show_replace)
```

### 2. Search Implementation

#### Text Search with PyQt6
```python
def perform_search(self, search_text):
    """Perform search using QTextDocument.find()."""
    # Create search flags
    flags = QTextDocument.FindFlag(0)
    if options['case_sensitive']:
        flags |= QTextDocument.FindFlag.FindCaseSensitively
    if options['whole_word']:
        flags |= QTextDocument.FindFlag.FindWholeWords

    # Perform search
    cursor = QTextCursor(self.target_editor.document())
    while True:
        cursor = self.target_editor.document().find(search_text, cursor, flags)
        if cursor.isNull():
            break
        self.current_matches.append(QTextCursor(cursor))
        cursor.mergeCharFormat(self.search_format)
```

#### Regular Expression Support
```python
if options['regex']:
    try:
        regex = QRegularExpression(search_text)
        if not options['case_sensitive']:
            regex.setPatternOptions(QRegularExpression.PatternOption.CaseInsensitiveOption)

        cursor = self.target_editor.document().find(regex, cursor, flags)
    except Exception:
        self.match_label.setText("Invalid regex")
```

### 3. Visual Feedback

#### Match Highlighting
```python
# Search format for highlighting matches
self.search_format = QTextCharFormat()
self.search_format.setBackground(QColor("#FFD700"))  # Gold background
self.search_format.setForeground(QColor("#000000"))  # Black text

# Apply highlighting to matches
cursor.mergeCharFormat(self.search_format)
```

#### Match Counter
```python
def update_match_counter(self):
    match_count = len(self.current_matches)
    if match_count == 0:
        self.match_label.setText("No matches")
    elif self.current_match_index >= 0:
        self.match_label.setText(f"{self.current_match_index + 1} of {match_count}")
    else:
        self.match_label.setText(f"{match_count} matches")
```

### 4. Integration with Main Window

#### Menu Integration
```python
# In MainWindow.__init__()
# Find/Replace actions
find_action = QAction("Find", self)
find_action.setShortcut("Ctrl+F")
find_action.triggered.connect(self.show_find_dialog)
edit_menu.addAction(find_action)

find_replace_action = QAction("Find and Replace", self)
find_replace_action.setShortcut("Ctrl+H")
find_replace_action.triggered.connect(self.show_find_replace_dialog)
edit_menu.addAction(find_replace_action)
```

#### Editor Context Detection
```python
def get_current_editor(self):
    """Get the currently active editor based on the current tab."""
    current_tab = self.tab_widget.currentIndex()
    if current_tab == 0:  # Editor tab
        return self.code_editor
    elif current_tab == 1:  # Helper Files tab
        return self.helpers_editor
    elif current_tab == 2:  # Code Templates tab
        if hasattr(self, 'template_code_preview') and not self.template_code_preview.isReadOnly():
            return self.template_code_preview
    return None
```

### 5. Replace Functionality

#### Single Replace
```python
def replace_current(self):
    """Replace the current match."""
    if not self.current_matches or self.current_match_index < 0:
        return

    cursor = self.current_matches[self.current_match_index]
    replace_text = self.replace_field.text()
    cursor.insertText(replace_text)

    # Refresh search to update matches
    self.on_search_text_changed()
```

#### Replace All
```python
def replace_all(self):
    """Replace all matches."""
    if not self.current_matches:
        return

    replace_text = self.replace_field.text()
    count = len(self.current_matches)

    # Replace from last to first to maintain cursor positions
    for cursor in reversed(self.current_matches):
        cursor.insertText(replace_text)

    QMessageBox.information(self, "Replace All", f"Replaced {count} occurrences.")
```

### 6. Keyboard Navigation

#### Shortcut Implementation
```python
def setup_shortcuts(self):
    """Set up keyboard shortcuts."""
    # Escape to close
    escape_shortcut = QShortcut(QKeySequence("Escape"), self)
    escape_shortcut.activated.connect(self.close_search)

    # F3 for find next
    f3_shortcut = QShortcut(QKeySequence("F3"), self)
    f3_shortcut.activated.connect(self.find_next)

    # Shift+F3 for find previous
    shift_f3_shortcut = QShortcut(QKeySequence("Shift+F3"), self)
    shift_f3_shortcut.activated.connect(self.find_previous)
```

### 7. Best Practices for Search Implementation

1. **Performance Optimization**:
   - Use QTextCursor for efficient text operations
   - Store match cursors to avoid re-searching
   - Clear highlights before new searches

2. **User Experience**:
   - Real-time search as user types
   - Visual feedback with highlighting
   - Clear match counter display
   - Smooth navigation between matches

3. **Error Handling**:
   - Validate regular expressions
   - Handle empty search strings
   - Graceful fallback for invalid patterns

4. **Memory Management**:
   - Clear match lists when closing
   - Properly disconnect signals
   - Remove highlights on widget destruction

### 8. Extending Search Functionality

To add new search features:

```python
class ExtendedSearchWidget(SearchWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.add_advanced_options()

    def add_advanced_options(self):
        # Add search in selection
        self.selection_only_cb = QCheckBox("Search in selection")

        # Add search history
        self.search_history = []
        self.search_field.setCompleter(QCompleter(self.search_history))
```