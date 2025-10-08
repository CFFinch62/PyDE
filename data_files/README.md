# Data Files Module

This module provides comprehensive functionality for handling various data file types in the PyDE IDE. It supports viewing, editing, and generating code templates for text, CSV, JSON, and XML files.

## Module Structure

- `data_files_manager.py`: Core functionality for managing data files
  - File operations (open, save, create new)
  - File validation with detailed error reporting
  - File information gathering and statistics
  - Content analysis and validation
  - Support for multiple file encodings

- `data_files_dialog.py`: UI components for the data files tab
  - File preview and editing with syntax highlighting
  - File information display with validation status
  - Code template insertion
  - File operations UI
  - Search functionality
  - Word wrap support
  - View/Edit mode toggle
  - Specialized viewers for different file types:
    - XML tree view
    - JSON tree view
    - CSV table view
    - Text editor with line numbers

- `data_files_templates.py`: Code templates for handling different file types
  - Basic templates for CSV, JSON, XML, and text files
  - Advanced templates with additional functionality (requires optional dependencies):
    - CSV handling with pandas (optional)
    - JSON handling with schema validation (optional)
    - XML handling with XPath support

## Features

### File Operations
- Open and view data files with specialized viewers
- Edit file contents with syntax highlighting
- Save changes with validation
- Create new files
- File validation for different formats with detailed error reporting
- Support for multiple file encodings (UTF-8, ASCII, Latin1, etc.)

### Code Templates
- Basic CSV file handling using standard library
- Advanced CSV file handling with pandas (optional)
- Basic JSON file handling
- Advanced JSON file handling with schema validation (optional)
- XML file handling with XPath support
- Text file processing
- Automatic file path insertion
- Example usage comments

### File Information
- File size and last modified date
- Content statistics (lines, words, characters)
- Format-specific information
- Validation status with error details
- Text analysis (paragraphs, sentences, line lengths)
- Encoding detection
- Line ending detection

### Specialized Viewers
- XML Tree View
  - Hierarchical display of XML structure
  - Attribute display
  - Expandable/collapsible nodes
- JSON Tree View
  - Hierarchical display of JSON structure
  - Support for arrays and objects
  - Value formatting
- CSV Table View
  - Tabular display of CSV data
  - Automatic delimiter detection
  - Column headers
  - Sortable columns

## Usage

The module is integrated into the main PyDE IDE through the Data Files tab. Users can:
1. Open data files through the file browser or Open File button
2. View and edit file contents in specialized viewers
3. See detailed file information in the info section
4. Insert code templates for handling the current file type:
   - Basic templates using standard library
   - Advanced templates if optional dependencies are installed
5. Toggle between view and edit modes
6. Search within file contents
7. Toggle word wrap
8. Save files with validation

## Dependencies

### Core Dependencies
- PyQt6 for UI components
- xml.etree.ElementTree for XML processing
- json for JSON processing
- csv for basic CSV handling

### Optional Dependencies
- pandas: For advanced CSV handling and data analysis
- jsonschema: For JSON validation

## Installation

The core functionality is included with PyDE. For enhanced features:

```bash
# Install optional dependencies for advanced features
pip install pandas jsonschema
```

## Feature Availability

| Feature | Core | With Optional Dependencies |
|---------|------|----------------------------|
| Basic CSV handling | ✓ | ✓ |
| Advanced CSV analysis | ✗ | ✓ |
| Basic JSON handling | ✓ | ✓ |
| JSON validation | ✗ | ✓ |
| XML handling | ✓ | ✓ |
| Text file handling | ✓ | ✓ | 