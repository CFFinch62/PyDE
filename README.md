# PyDE - Python Development Environment

A modern, feature-rich Python IDE built with PyQt6, designed to be both user-friendly and extensible.

## Features

- **Modern UI**: Clean, dark-themed interface with syntax highlighting
- **Project Management**: Create and manage multiple Python projects
- **Code Editor**: Advanced code editing with syntax highlighting and line numbers
- **Search & Replace**: Comprehensive find/replace functionality with advanced options
- **Code Templates**: Pre-built and customizable code templates
- **Helper Files**: Manage and organize helper functions and utilities
- **Integrated Terminal**: Built-in terminal for running commands and scripts
- **Tutorial System**: Interactive tutorials for learning Python
- **Settings Management**: Customizable editor settings and appearance
- **Code Quality Tools**:
  - Real-time code linting with Pylint
  - Visual error highlighting with red underlines
  - Error messages shown in status bar and right-click dialog
  - Automatic code formatting with Black
  - Configurable linting rules via pyproject.toml
- **Data File Management**: Comprehensive support for data files:
  - View and edit CSV, JSON, XML, and text files
  - Specialized viewers for each file type
  - File validation and error reporting
  - Code template generation
  - File information and statistics
  - Basic CSV handling with standard library
  - Advanced CSV handling with pandas (optional)
  - JSON validation with jsonschema (optional)

## Requirements

### Core Requirements
- Python 3.8 or higher
- PyQt6
- Anaconda (recommended for development)

### Optional Dependencies
- pandas: For advanced CSV handling and data analysis
- jsonschema: For JSON validation

## Installation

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

## Project Structure

```
pyde/
├── pyde.py              # Main application file
├── settings_manager.py  # Settings management
├── templates/           # Code templates
│   ├── templates.json
│   └── user_templates.json
├── tutorials/          # Tutorial content
├── ui/                 # UI components
│   ├── code_editor.py
│   ├── syntax_highlighter.py
│   ├── terminal_widget.py
│   ├── file_browser_widget.py
│   └── search_widget.py
├── data_files/         # Data file management
│   ├── data_files_manager.py
│   ├── data_files_dialog.py
│   └── data_files_templates.py
└── projects/          # User projects directory
```

## Usage

### Creating a New Project
1. Click "New Project" in the project browser
2. Enter a project name
3. Start adding Python files to your project

### Using Search & Replace
1. **Find (Ctrl+F)**:
   - Search for text in the current editor (main code editor or helper files)
   - Real-time highlighting of all matches with gold background
   - Case-sensitive search option
   - Whole word search option
   - Regular expression search support
   - Match counter showing current match and total matches

2. **Find & Replace (Ctrl+H)**:
   - All find functionality plus replace capabilities
   - Replace current match or replace all matches
   - Confirmation dialog for replace all operations
   - Same advanced search options as find

3. **Navigation**:
   - **F3**: Find next match
   - **Shift+F3**: Find previous match
   - **Escape**: Close search widget
   - Automatic scrolling to ensure matches are visible

4. **Advanced Options**:
   - **Case Sensitive**: Match exact case
   - **Whole Word**: Match complete words only
   - **Regular Expression**: Use regex patterns for complex searches

### Using Code Quality Tools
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

### Using Code Templates
1. Switch to the "Code Templates" tab
2. Select a template from the list
3. Click "Insert Template" to add it to your code

### Managing Data Files
1. Switch to the "Data Files" tab
2. Open or create data files (CSV, JSON, XML, text)
3. Use specialized viewers for each file type
4. View file information and validation status
5. Insert code templates for data handling:
   - Basic CSV handling using standard library
   - Advanced CSV handling with pandas (if installed)
   - JSON validation with jsonschema (if installed)
6. Toggle between view and edit modes

### Running Code
- Use the "Run Code" button to execute the current file
- Use "Run in Terminal" for interactive execution
- Press F5 for quick execution

### Managing Helper Files
1. Switch to the "Helper Files" tab
2. Add helper functions and utilities
3. Import and use them in your main code

## Keyboard Shortcuts

### File Operations
- **Ctrl+N**: New project
- **Ctrl+O**: Open project
- **Ctrl+S**: Save current file

### Code Execution
- **Ctrl+R**: Run current file
- **F5**: Run with input

### Search & Replace
- **Ctrl+F**: Find
- **Ctrl+H**: Find and Replace
- **F3**: Find Next
- **Shift+F3**: Find Previous
- **Escape**: Close search widget

### Code Quality
- **Ctrl+L**: Lint code
- **Ctrl+Shift+F**: Format code

### Dialogs & Tools
- **Ctrl+T**: Open templates dialog
- **Ctrl+Alt+H**: Open helper files dialog
- **Ctrl+D**: Open data files dialog
- **F1**: Open tutorials

## Development

### Adding New Features
1. Create new UI components in the `ui/` directory
2. Add new functionality to the main window class
3. Update settings if needed
4. Test thoroughly before committing

### Creating Custom Templates
1. Use the template editor to create new templates
2. Templates are stored in `templates/user_templates.json`
3. Share templates by exporting the JSON file

### Creating Tutorials
1. Use the tutorial editor to create new tutorials
2. Tutorials are stored in the `tutorials/` directory
3. Follow the existing tutorial format

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- PyQt6 for the GUI framework
- Python community for inspiration and best practices