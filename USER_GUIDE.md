# PyDE User Guide

Welcome to PyDE (Python Development Environment), a modern, feature-rich Python IDE designed to be both user-friendly and extensible. This guide will help you get started and make the most of PyDE's features.

## Table of Contents
1. [Getting Started](#getting-started)
2. [Core Features](#core-features)
3. [Project Management](#project-management)
4. [Code Editor](#code-editor)
5. [Helper Files](#helper-files)
6. [Data Files](#data-files)
7. [Code Templates](#code-templates)
8. [Tutorials](#tutorials)
9. [Terminal](#terminal)
10. [Settings and Customization](#settings-and-customization)
11. [Troubleshooting](#troubleshooting)

## Getting Started

### Installation
1. Clone the repository:
```bash
git clone https://github.com/yourusername/pyde.git
cd pyde
```

2. Install core dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Install additional features:
```bash
pip install pandas jsonschema
```

4. Run the application:
```bash
python pyde.py
```

### Requirements
- Python 3.8 or higher
- PyQt6
- Anaconda (recommended for development)

### Optional Dependencies
- pandas: For advanced CSV handling and data analysis
- jsonschema: For JSON validation

## Core Features

### Modern UI
- Clean, dark-themed interface with syntax highlighting
- Customizable themes (light/dark mode)
- Intuitive layout with resizable panels
- Status bar with execution time and progress indicators

### Code Quality Tools
- Real-time code linting with Pylint
- Visual error highlighting with red underlines
- Error messages shown in status bar and right-click dialog
- Automatic code formatting with Black
- Configurable linting rules via pyproject.toml

## Project Management

### Creating a New Project
1. Click "New Project" in the project browser
2. Enter a project name
3. Start adding Python files to your project

### Project Structure
```
projects/
└── project_name/
    ├── src/
    ├── tests/
    ├── data/           # Data files directory
    └── project.json
```

### Managing Projects
- Create new projects
- Rename existing projects
- Switch between projects
- Organize files within projects
- Refresh project list

## Code Editor

### Features
- Syntax highlighting
- Line numbers
- Auto-indentation
- Code folding
- Multiple tabs
- Find and replace
- Word wrap

### Keyboard Shortcuts
- F5: Run current file
- F6: Run in terminal
- Ctrl+S: Save file
- Ctrl+Shift+S: Save as
- Ctrl+N: New scratch file
- Tab: Indent
- Shift+Tab: Dedent
- Ctrl+Shift+F: Format code
- Ctrl+Shift+L: Lint code

### Code Quality
1. **Linting**:
   - Run the linter using the "Lint Code" button or keyboard shortcut
   - Errors are highlighted in red with wavy underlines
   - Hover over error lines to see messages in the status bar
   - Right-click on error lines to see detailed messages in a dialog
   - Configure linting rules in pyproject.toml

2. **Code Formatting**:
   - Format code using the "Format Code" button or keyboard shortcut
   - Automatic formatting follows Black's style guide
   - Configure formatting rules in pyproject.toml

## Helper Files

Helper files are a powerful feature that allows you to organize your code and create reusable functions.

### Creating Helper Files
1. Click the "Add Helper File" button
2. Enter a filename (e.g., `helpers.py`, `math_utils.py`, etc.)
3. The file will be created with a template including:
   - A docstring with the problem number
   - An example function with documentation
   - Comments guiding where to add more functions

### Using Helper Functions
You can use helper functions in your main solution in several ways:

1. **Import Specific Functions**:
```python
from helpers import is_prime, gpf
```

2. **Import with Aliases**:
```python
from helpers import is_prime as check_prime, gpf as greatest_prime_factor
```

3. **Import the Entire Module**:
```python
import helpers
```

### Testing Helper Functions
1. Select the helper file containing the function
2. Click "Test Helper Function"
3. Enter the function name
4. Enter arguments in one of these formats:
   - Positional: `1, 2, 'hello'`
   - Keyword: `x=1, y=2, name='test'`
   - Mixed: `1, 2, name='test'`

### Best Practices
1. **Organization**: Group related functions together in helper files
2. **Documentation**: Include docstrings explaining what each function does
3. **Naming**: Use clear, descriptive names for functions and files
4. **Testing**: Test helper functions independently before using them in your solution
5. **Reusability**: Write helper functions to be reusable across different problems

## Data Files

The Data Files module provides comprehensive functionality for handling various data file types.

### Supported File Types
- CSV files
- JSON files
- XML files
- Text files

### Features
1. **File Operations**:
   - Open and view data files with specialized viewers
   - Edit file contents with syntax highlighting
   - Save changes with validation
   - Create new files
   - File validation for different formats
   - Support for multiple file encodings

2. **Code Templates**:
   - Basic CSV file handling using standard library
   - Advanced CSV file handling with pandas (optional)
   - Basic JSON file handling
   - Advanced JSON file handling with schema validation (optional)
   - XML file handling with XPath support
   - Text file processing

3. **File Information**:
   - File size and last modified date
   - Content statistics (lines, words, characters)
   - Format-specific information
   - Validation status with error details
   - Text analysis
   - Encoding detection
   - Line ending detection

### Specialized Viewers
1. **XML Tree View**:
   - Hierarchical display of XML structure
   - Attribute display
   - Expandable/collapsible nodes

2. **JSON Tree View**:
   - Hierarchical display of JSON structure
   - Support for arrays and objects
   - Value formatting

3. **CSV Table View**:
   - Tabular display of CSV data
   - Automatic delimiter detection
   - Column headers
   - Sortable columns

## Code Templates

### Using Templates
1. Switch to the "Code Templates" tab
2. Select a template from the list
3. Click "Insert Template" to add it to your code

### Creating Custom Templates
1. Use the template editor to create new templates
2. Templates are stored in `templates/user_templates.json`
3. Share templates by exporting the JSON file

## Tutorials

### Accessing Tutorials
1. Click on the "Help" menu
2. Select "Tutorials"
3. Choose a tutorial from the list

### Tutorial Features
- Step-by-step guidance
- Interactive interface highlighting
- Code examples
- Practice exercises
- Progress tracking

### Creating Tutorials
1. Click on the "Help" menu
2. Select "Tutorial Editor"
3. Create new tutorials with:
   - Step-by-step instructions
   - Interactive actions
   - Code examples
   - Markdown formatting

## Terminal

### Features
- Integrated terminal for running commands
- Project-specific working directories
- Command history
- Output capture
- Interactive execution

### Using the Terminal
1. Toggle terminal visibility with Ctrl+`
2. Run commands directly in the terminal
3. Execute Python files with `python filename.py`
4. Use standard shell commands

## Settings and Customization

### Available Settings
1. **Editor Settings**:
   - Font family and size
   - Tab size
   - Word wrap
   - Line numbers
   - Syntax highlighting colors

2. **Theme Settings**:
   - Light/Dark mode
   - Custom color schemes
   - UI element styling

3. **Code Quality Settings**:
   - Linting rules
   - Formatting preferences
   - Error display options

### Applying Settings
1. Click on the "File" menu
2. Select "Settings"
3. Modify settings as needed
4. Click "Apply" to save changes

## Troubleshooting

### Common Issues

1. **UI Freezing**:
   - Use QThread for long operations
   - Implement progress indicators
   - Break operations into smaller chunks

2. **Memory Leaks**:
   - Properly disconnect signals
   - Clear references to large objects
   - Use weak references where appropriate

3. **File System Issues**:
   - Check file permissions
   - Handle file locks
   - Implement file backup

4. **Data File Issues**:
   - Validate file formats
   - Handle encoding issues
   - Implement proper error reporting
   - Check for optional dependencies

### Getting Help
- Check the tutorials for step-by-step guidance
- Use the built-in help system
- Contact the development team for support
- Report issues to the develpoment team

## Acknowledgments

- PyQt6 for the GUI framework
- Python community for inspiration and best practices 