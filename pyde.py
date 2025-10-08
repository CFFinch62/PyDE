import sys
import re
import traceback
import time
import os
import tempfile
import subprocess
import webbrowser
from datetime import datetime
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                            QHBoxLayout, QTextEdit, QPushButton, QLabel,
                            QSplitter, QComboBox, QFrame, QMessageBox,
                            QProgressBar, QStatusBar, QTabWidget, QFileDialog,
                            QListWidget, QInputDialog, QLineEdit, QDialog, QToolBar,
                            QGroupBox, QMenu, QMenuBar)
from PyQt6.QtCore import Qt, QUrl, QProcess, QTimer, QProcessEnvironment, QThread, pyqtSignal, QSize
from PyQt6.QtGui import QFont, QTextCharFormat, QColor, QAction, QDesktopServices, QTextCursor, QIcon, QPixmap, QKeyEvent, QKeySequence
from settings_manager import SettingsManager
from settings_dialog import SettingsDialog
from ui.code_editor import CodeEditor
from ui.syntax_highlighter import PythonHighlighter
from ui.terminal_widget import TerminalWidget
from ui.file_browser_widget import FileTreeWidget
from ui.console_widget import ConsoleWidget
from ui.debug_widget import DebugWidget
from ui.search_widget import SearchWidget
from debug_integration import DebugIntegration
from templates_manager import TemplatesManager
from template_editor_dialog import TemplateEditorDialog
from templates_dialog import TemplatesDialog
from tutorial_dialog import TutorialDialog
from tutorial_editor_dialog import TutorialEditorDialog
from tutorial_manager import TutorialManager
from scat_integration import SCATAnalysisWidget
from data_files import DataFilesDialog, DataFilesManager, DataFilesTemplates
from helpers import HelperFilesManager, HelperTestDialog

# Set Qt platform plugin path
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = '/opt/anaconda3/lib/python3.12/site-packages/PyQt6/Qt6/plugins/platforms'

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Initialize managers first
        self.settings_manager = SettingsManager()
        self.templates_manager = TemplatesManager()
        self.helper_manager = HelperFilesManager()  # Add helper manager

        # Add flag to track if linting was performed
        self.linting_performed = False

        # Set up the main window
        self.setWindowTitle("PyDE - Python Development Environment")
        self.setGeometry(100, 100, 1200, 800)

        # Center the window on screen
        self._center_window()

        # Set application icon
        app_icon = QIcon("Pyde.png")
        self.setWindowIcon(app_icon)
        QApplication.instance().setWindowIcon(app_icon)

        # Tutorial mode flags
        self.in_tutorial_mode = False
        self.prev_project = None
        self.prev_file = None

        # Create menu bar
        menu_bar = self.menuBar()

        # File menu
        file_menu = menu_bar.addMenu("File")

        # New project action
        new_project_action = QAction("New Project", self)
        new_project_action.triggered.connect(self.create_new_project)
        file_menu.addAction(new_project_action)

        # New file action
        new_file_action = QAction("New File", self)
        new_file_action.triggered.connect(self.create_new_file)
        file_menu.addAction(new_file_action)

        file_menu.addSeparator()

        # Save action
        save_action = QAction("Save", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(self.save_current_file)
        file_menu.addAction(save_action)

        # Save As action
        save_as_action = QAction("Save As...", self)
        save_as_action.setShortcut("Ctrl+Shift+S")
        save_as_action.triggered.connect(self.save_file_as)
        file_menu.addAction(save_as_action)

        file_menu.addSeparator()

        # Settings action
        settings_action = QAction("Settings", self)
        settings_action.triggered.connect(self.show_settings_dialog)
        file_menu.addAction(settings_action)

        file_menu.addSeparator()

        # Exit action
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Theme menu
        theme_menu = menu_bar.addMenu("Theme")

        # Light theme action
        light_theme_action = QAction("Light Mode", self)
        light_theme_action.triggered.connect(lambda: self.apply_theme("light"))
        theme_menu.addAction(light_theme_action)

        # Dark theme action
        dark_theme_action = QAction("Dark Mode", self)
        dark_theme_action.triggered.connect(lambda: self.apply_theme("dark"))
        theme_menu.addAction(dark_theme_action)

        # Edit menu
        edit_menu = menu_bar.addMenu("Edit")

        # Clear editor action (New Scratch File)
        clear_editor_action = QAction("New Scratch File", self)
        clear_editor_action.setShortcut("Ctrl+N")
        clear_editor_action.triggered.connect(self.clear_editor)
        edit_menu.addAction(clear_editor_action)

        edit_menu.addSeparator()

        # Indent action
        indent_action = QAction("Indent", self)
        indent_action.setShortcut("Tab")
        indent_action.triggered.connect(self.indent_text)
        edit_menu.addAction(indent_action)

        # Dedent action
        dedent_action = QAction("Dedent", self)
        dedent_action.setShortcut("Shift+Tab")
        dedent_action.triggered.connect(self.dedent_text)
        edit_menu.addAction(dedent_action)

        edit_menu.addSeparator()

        # Find/Replace actions
        find_action = QAction("Find", self)
        find_action.setShortcut("Ctrl+F")
        find_action.triggered.connect(self.show_find_dialog)
        edit_menu.addAction(find_action)

        find_replace_action = QAction("Find and Replace", self)
        find_replace_action.setShortcut("Ctrl+H")
        find_replace_action.triggered.connect(self.show_find_replace_dialog)
        edit_menu.addAction(find_replace_action)

        find_next_action = QAction("Find Next", self)
        find_next_action.setShortcut("F3")
        find_next_action.triggered.connect(self.find_next)
        edit_menu.addAction(find_next_action)

        find_previous_action = QAction("Find Previous", self)
        find_previous_action.setShortcut("Shift+F3")
        find_previous_action.triggered.connect(self.find_previous)
        edit_menu.addAction(find_previous_action)

        edit_menu.addSeparator()

        # Code Tools submenu
        code_tools_menu = edit_menu.addMenu("Code Tools")

        # Format code action
        format_code_action = QAction("Format Code", self)
        format_code_action.setShortcut("Ctrl+Shift+F")
        format_code_action.triggered.connect(self.format_code)
        code_tools_menu.addAction(format_code_action)

        # Lint code action
        lint_code_action = QAction("Lint Code", self)
        lint_code_action.setShortcut("Ctrl+Shift+L")
        lint_code_action.triggered.connect(self.lint_code)
        code_tools_menu.addAction(lint_code_action)

        # SCAT Analysis action
        scat_analysis_action = QAction("Code Analysis (SCAT)", self)
        scat_analysis_action.setShortcut("Ctrl+Shift+A")
        scat_analysis_action.triggered.connect(self.show_analysis_tab)
        code_tools_menu.addAction(scat_analysis_action)

        # Run menu
        run_menu = menu_bar.addMenu("Run")
        run_action = QAction("Run Current File", self)
        run_action.setShortcut("F5")
        run_action.triggered.connect(self.run_current_file)
        run_menu.addAction(run_action)

        # Add action to run in terminal
        run_in_terminal_action = QAction("Run in Terminal", self)
        run_in_terminal_action.setShortcut("F6")
        run_in_terminal_action.triggered.connect(self.run_in_terminal)
        run_menu.addAction(run_in_terminal_action)

        # Terminal menu
        terminal_menu = menu_bar.addMenu("Terminal")

        # Show/Hide Terminal action
        toggle_terminal_action = QAction("Toggle Terminal", self)
        toggle_terminal_action.setShortcut("Ctrl+`")  # Common shortcut in many IDEs
        toggle_terminal_action.triggered.connect(self.toggle_terminal)
        terminal_menu.addAction(toggle_terminal_action)

        # Restart Terminal action
        restart_terminal_action = QAction("Restart Terminal", self)
        restart_terminal_action.triggered.connect(lambda: self.terminal_widget.restart())
        terminal_menu.addAction(restart_terminal_action)



        # Help menu
        help_menu = menu_bar.addMenu("Help")
        welcome_action = QAction("Welcome", self)
        welcome_action.triggered.connect(self.show_welcome_dialog)
        help_menu.addAction(welcome_action)

        # Add Tutorials menu item
        tutorials_action = QAction("Tutorials", self)
        tutorials_action.triggered.connect(self.show_tutorials_dialog)
        help_menu.addAction(tutorials_action)

        # Add Tutorial Editor menu item
        tutorial_editor_action = QAction("Tutorial Editor", self)
        tutorial_editor_action.triggered.connect(self.show_tutorial_editor_dialog)
        help_menu.addAction(tutorial_editor_action)

        # Add User Guide menu item (renamed from Info)
        user_guide_action = QAction("User Guide", self)
        user_guide_action.triggered.connect(self.show_info_dialog)
        help_menu.addAction(user_guide_action)

        # Add About menu item at the end
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about_dialog)
        help_menu.addAction(about_action)

        # Create status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

        # Add progress bar to status bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setFixedWidth(100)
        self.progress_bar.setVisible(False)
        self.status_bar.addPermanentWidget(self.progress_bar)

        # Add execution time label to status bar
        self.execution_time_label = QLabel()
        self.execution_time_label.setVisible(False)
        self.status_bar.addPermanentWidget(self.execution_time_label)

        # Create main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)

        # Create splitter for left and right panels
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left panel (Project and File browsers)
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)

        # Project browser section
        project_browser_group = QGroupBox("Projects")
        project_browser_layout = QVBoxLayout()

        # Project browser
        self.project_browser = QListWidget()
        # Set maximum height for project browser to make it more compact
        self.project_browser.setMaximumHeight(120)
        self.project_browser.currentItemChanged.connect(self.on_project_selected)
        project_browser_layout.addWidget(self.project_browser)

        # Project controls
        project_controls = QHBoxLayout()
        self.new_project_button = QPushButton("New Project")
        self.new_project_button.clicked.connect(self.create_new_project)
        self.rename_project_button = QPushButton("Rename")
        self.rename_project_button.clicked.connect(self.rename_project)
        self.refresh_projects_button = QPushButton("Refresh")
        self.refresh_projects_button.clicked.connect(self.refresh_projects)
        project_controls.addWidget(self.new_project_button)
        project_controls.addWidget(self.rename_project_button)
        project_controls.addWidget(self.refresh_projects_button)
        project_browser_layout.addLayout(project_controls)

        project_browser_group.setLayout(project_browser_layout)
        left_layout.addWidget(project_browser_group, 1)  # Add with stretch factor of 1

        # File browser section
        file_browser_group = QGroupBox("Files")
        file_browser_layout = QVBoxLayout()

        # Replace list widget with tree widget for file browser
        self.file_browser = FileTreeWidget()
        self.file_browser.fileSelected.connect(self.on_file_selected_new)
        self.file_browser.fileStructureChanged.connect(self.on_file_structure_changed)
        file_browser_layout.addWidget(self.file_browser)

        file_browser_group.setLayout(file_browser_layout)
        left_layout.addWidget(file_browser_group, 3)  # Add with stretch factor of 3

        # Store current project and file
        self.current_project = None
        self.current_file = None

        # Right panel (Code editor and helper files)
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)

        # Tab widget for solution, helper files, and data files
        self.tab_widget = QTabWidget()

        # Solution tab
        solution_tab = QWidget()
        solution_layout = QVBoxLayout(solution_tab)
        self.code_editor = CodeEditor(settings_manager=self.settings_manager)
        solution_layout.addWidget(self.code_editor)
        self.tab_widget.addTab(solution_tab, "Editor")

        # Helper files tab
        helpers_tab = QWidget()
        helpers_layout = QVBoxLayout(helpers_tab)

        # Helper files list and controls
        helpers_controls = QHBoxLayout()
        self.add_helper_button = QPushButton("Add Helper File")
        self.delete_helper_button = QPushButton("Delete Helper File")
        self.test_helper_button = QPushButton("Test Helper Function")
        self.save_helper_button = QPushButton("Save Helper File")
        self.load_helper_button = QPushButton("Load Helper File")
        helpers_controls.addWidget(self.add_helper_button)
        helpers_controls.addWidget(self.delete_helper_button)
        helpers_controls.addWidget(self.test_helper_button)
        helpers_controls.addWidget(self.save_helper_button)
        helpers_controls.addWidget(self.load_helper_button)

        # Helper files list
        self.helper_files_list = QListWidget()
        self.helper_files_list.setStyleSheet("""
            QListWidget {
                background-color: #1E1E1E;
                color: #D4D4D4;
                border: none;
                padding: 5px;
            }
            QListWidget::item {
                padding: 5px;
                border-bottom: 1px solid #333;
            }
            QListWidget::item:selected {
                background-color: #0078D7;
            }
        """)
        self.helper_files_list.setFixedHeight(100)  # Set fixed height for the list

        # Helper editor
        self.helpers_editor = CodeEditor(settings_manager=self.settings_manager)
        helpers_layout.addLayout(helpers_controls)
        helpers_layout.addWidget(self.helper_files_list)
        helpers_layout.addWidget(self.helpers_editor)

        # Add helpers tab to tab widget
        self.tab_widget.addTab(helpers_tab, "Helper Files")

        # Add code templates tab
        templates_tab = QWidget()
        templates_layout = QVBoxLayout(templates_tab)

        # Create splitter for templates tab
        templates_splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left side - Templates list
        templates_list_widget = QWidget()
        templates_list_layout = QVBoxLayout(templates_list_widget)
        templates_list_layout.addWidget(QLabel("Available Templates:"))

        # Templates list
        self.templates_list = QListWidget()
        self.templates_list.currentItemChanged.connect(self.show_template_details)
        self.templates_list.setStyleSheet("""
            QListWidget {
                background-color: #1E1E1E;
                color: #D4D4D4;
                border: none;
                padding: 5px;
            }
            QListWidget::item {
                padding: 5px;
                border-bottom: 1px solid #333;
            }
            QListWidget::item:selected {
                background-color: #0078D7;
            }
        """)
        templates_list_layout.addWidget(self.templates_list)

        # Template controls
        templates_button_layout = QHBoxLayout()
        self.new_template_button = QPushButton("New Template")
        self.new_template_button.clicked.connect(self.create_new_template)
        self.insert_template_button = QPushButton("Insert Template")
        self.insert_template_button.clicked.connect(self.insert_template)
        templates_button_layout.addWidget(self.new_template_button)
        templates_button_layout.addWidget(self.insert_template_button)
        templates_list_layout.addLayout(templates_button_layout)

        # Right side - Template details and preview
        templates_details_widget = QWidget()
        templates_details_layout = QVBoxLayout(templates_details_widget)

        # Template description
        templates_details_layout.addWidget(QLabel("Template Details:"))
        self.template_description_label = QLabel()
        self.template_description_label.setStyleSheet("color: yellow;")
        self.template_description_label.setWordWrap(True)
        templates_details_layout.addWidget(self.template_description_label)

        # Template code preview
        templates_details_layout.addWidget(QLabel("Code Preview:"))
        self.template_code_preview = CodeEditor(settings_manager=self.settings_manager)
        self.template_code_preview.setReadOnly(True)

        # Apply settings for template code preview using stored settings
        self.settings_manager.apply_templates_editor_settings(self.template_code_preview)
        templates_details_layout.addWidget(self.template_code_preview)

        # Add widgets to splitter
        templates_splitter.addWidget(templates_list_widget)
        templates_splitter.addWidget(templates_details_widget)

        # Set initial splitter sizes
        templates_splitter.setSizes([200, 400])

        # Add splitter to layout
        templates_layout.addWidget(templates_splitter)

        # Add templates tab to tab widget
        self.tab_widget.addTab(templates_tab, "Code Templates")

        # Load templates into list
        self.load_templates()

        # Add data files tab
        self.data_files_dialog = DataFilesDialog(self)
        self.tab_widget.addTab(self.data_files_dialog, "Data Files")

        # Add console tab
        self.console_widget = ConsoleWidget(self)
        self.tab_widget.addTab(self.console_widget, "Console")

        # Add debug tab
        self.debug_widget = DebugWidget(self, self.settings_manager)
        self.tab_widget.addTab(self.debug_widget, "Debug")

        # Add SCAT analysis tab
        self.scat_widget = SCATAnalysisWidget(self)
        self.tab_widget.addTab(self.scat_widget, "Analysis")

        # Initialize debug integration
        self.debug_integration = DebugIntegration(self.debug_widget, self)

        right_layout.addWidget(self.tab_widget)

        # Add panels to splitter
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)

        # Set initial splitter sizes
        splitter.setSizes([400, 800])

        # Add splitter to main layout
        main_layout.addWidget(splitter)

        # Create terminal panel (hidden by default)
        self.terminal_widget = TerminalWidget()
        self.terminal_widget.setVisible(False)
        self.terminal_widget.close_btn.clicked.connect(self.toggle_terminal)
        self.terminal_widget.processFinished.connect(self.on_terminal_finished)

        # Add the terminal widget to the main layout
        main_layout.addWidget(self.terminal_widget)

        # Create bottom bar with buttons
        bottom_bar = QHBoxLayout()
        self.new_button = QPushButton("Scratch Pad")
        self.new_button.setToolTip("Clear editor for scratch coding")
        self.run_button = QPushButton("Run Code")
        self.run_in_terminal_button = QPushButton("Run in Terminal")
        self.save_button = QPushButton("Save File")
        self.save_as_button = QPushButton("Save As...")
        bottom_bar.addWidget(self.new_button)
        bottom_bar.addWidget(self.run_button)
        bottom_bar.addWidget(self.run_in_terminal_button)
        bottom_bar.addWidget(self.save_button)
        bottom_bar.addWidget(self.save_as_button)

        # Add bottom bar to main layout
        main_layout.addLayout(bottom_bar)

        # Set up syntax highlighters
        self.highlighter = PythonHighlighter(self.code_editor.document(), self.settings_manager)
        self.helpers_highlighter = PythonHighlighter(self.helpers_editor.document(), self.settings_manager)

        # Connect signals
        self.new_button.clicked.connect(self.clear_editor)
        self.run_button.clicked.connect(self.run_current_file)
        self.run_in_terminal_button.clicked.connect(self.run_in_terminal)
        self.save_button.clicked.connect(self.save_current_file)
        self.save_as_button.clicked.connect(self.save_file_as)
        self.add_helper_button.clicked.connect(self.add_helper_file)
        self.delete_helper_button.clicked.connect(self.delete_helper_file)
        self.test_helper_button.clicked.connect(self.test_helper_function)
        self.save_helper_button.clicked.connect(self.save_current_helper_file)
        self.load_helper_button.clicked.connect(self.load_shared_helper_file)

        # Connect tab widget signals
        self.tab_widget.currentChanged.connect(self.handle_tab_change)

        # Connect helper file signals
        self.helper_files_list.currentItemChanged.connect(self.on_helper_file_selected)
        self.helper_manager.file_opened.connect(self.on_helper_file_opened)
        self.helper_manager.file_saved.connect(self.on_helper_file_saved)
        self.helper_manager.error_occurred.connect(self.on_helper_error)

        # Connect debug signals
        self.debug_widget.debugCommandExecuted.connect(self.on_debug_command)

        # Add insert import button to helper controls
        self.insert_import_button = QPushButton("Insert Import")
        self.insert_import_button.clicked.connect(self.insert_helper_import)
        helpers_controls.addWidget(self.insert_import_button)

        # Refresh helper files list
        self.refresh_helper_files()

        # Apply settings after all UI components are created
        self.apply_settings()

        # Force rehighlighting of all editors to apply saved settings
        if hasattr(self, 'highlighter'):
            self.highlighter.update_highlighting_rules()
            self.highlighter.rehighlight()
        if hasattr(self, 'helpers_highlighter'):
            self.helpers_highlighter.update_highlighting_rules()
            self.helpers_highlighter.rehighlight()

        # Initialize search widgets
        self.search_widget = None
        self.find_replace_widget = None

        # Initialize project browser
        self.refresh_projects()

    def on_project_selected(self, current, previous):
        """Handle project selection in the project browser."""
        if current is None:
            return

        # Get the selected project name
        project_name = current.text()
        self.current_project = project_name

        # Update status bar
        self.status_bar.showMessage(f"Project: {project_name}")

        # Set the root path for the file browser to the selected project directory
        project_path = os.path.join("projects", project_name)
        self.file_browser.set_root_path(project_path)

    def on_file_selected_new(self, file_path):
        """Handle file selection in the file tree browser."""
        # Exit tutorial mode if we're in it
        if self.in_tutorial_mode:
            self.exit_tutorial_mode()

        # Verify the file exists before proceeding
        if not os.path.isfile(file_path):
            return

        # Extract the filename from the path
        old_file = self.current_file  # For debugging
        self.current_file = os.path.basename(file_path)

        # Load the file content
        self.load_file_from_path(file_path)

        # Ensure we're on the editor tab
        self.tab_widget.setCurrentIndex(0)

    def on_file_structure_changed(self):
        """Handle file structure changes (add/delete/rename)."""
        # If we have a current project, refresh the file browser
        if self.current_project:
            project_path = os.path.join("projects", self.current_project)
            self.file_browser.refresh()

    def load_file_from_path(self, file_path):
        """Load a file into the editor from its full path."""
        try:
            # Only process files that exist and we can edit
            if not os.path.isfile(file_path):
                print(f"DEBUG: File does not exist: {file_path}")
                return

            with open(file_path, 'r') as f:
                content = f.read()
                self.code_editor.setPlainText(content)
                print(f"DEBUG: Loaded file {file_path} with {len(content)} bytes")

            # Update tab title with filename
            self.tab_widget.setTabText(0, os.path.basename(file_path))

            # Update status bar
            self.status_bar.showMessage(f"Project: {self.current_project} | File: {self.current_file}")

            # Reset linting flag when loading a new file
            self.linting_performed = False

            # Ensure the code editor has focus after loading
            self.code_editor.setFocus()

            # Make sure we're on the editor tab
            self.tab_widget.setCurrentIndex(0)
        except Exception as e:
            print(f"DEBUG: Error loading file: {str(e)}")
            QMessageBox.critical(self, "Error", f"Failed to load file: {str(e)}")

    def create_new_project(self):
        """Create a new project folder."""
        # Get project name from user
        name, ok = QInputDialog.getText(
            self,
            "New Project",
            "Enter project name:",
            QLineEdit.EchoMode.Normal
        )

        if not ok or not name:
            return

        # Create project directory
        project_path = os.path.join("projects", name)
        try:
            os.makedirs(project_path, exist_ok=True)
            # Refresh project list
            self.refresh_projects()
            # Select the new project
            for i in range(self.project_browser.count()):
                if self.project_browser.item(i).text() == name:
                    self.project_browser.setCurrentRow(i)
                    break
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create project: {str(e)}")

    def refresh_projects(self):
        """Refresh the project browser list."""
        # Clear current list
        self.project_browser.clear()

        # Check if projects directory exists
        projects_dir = "projects"
        if not os.path.exists(projects_dir):
            os.makedirs(projects_dir, exist_ok=True)

        # List all directories in the projects folder
        try:
            for item in os.listdir(projects_dir):
                item_path = os.path.join(projects_dir, item)
                if os.path.isdir(item_path):
                    self.project_browser.addItem(item)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load projects: {str(e)}")

        # Restore current project selection if possible
        if self.current_project:
            for i in range(self.project_browser.count()):
                if self.project_browser.item(i).text() == self.current_project:
                    self.project_browser.setCurrentRow(i)
                    break

    def create_new_file(self):
        """Create a new file in the current project."""
        if not self.current_project:
            QMessageBox.warning(self, "Warning", "Please select a project first")
            return

        # Use the file browser's create file functionality
        project_path = os.path.join("projects", self.current_project)
        self.file_browser.create_new_file(parent_dir=project_path)

    def delete_file(self):
        """Delete the selected file."""
        # Use the file browser's delete functionality
        self.file_browser.delete_selected()

    def run_current_file(self):
        """Run the current file or code in the editor and display output."""
        # Import modules needed for the function
        import tempfile
        import re

        # Get the code content
        code_content = self.code_editor.toPlainText().strip()

        # If we have no content, show warning
        if not code_content:
            QMessageBox.warning(self, "Warning", "No code to run")
            return

        # Check if code contains input() calls - if so, use interactive execution
        if self.code_needs_input(code_content):
            self.run_interactive_code(code_content)
            return

        # Check if debug is enabled
        debug_enabled = hasattr(self, 'debug_widget') and self.debug_widget.debug_enabled_checkbox.isChecked()

        # In tutorial mode, we always use a temporary file
        if self.in_tutorial_mode or not (self.current_project and self.current_file):
            # Create a temporary file in the system temp directory
            with tempfile.NamedTemporaryFile(suffix='.py', delete=False) as temp_file:
                temp_file.write(code_content.encode('utf-8'))
                file_path = temp_file.name

                # In tutorial mode, show a message that this is a tutorial example
                if self.in_tutorial_mode:
                    self.status_bar.showMessage("Running tutorial example (not saved to any project file)", 3000)
        else:
            # Regular project file - save it first
            self.save_current_file()
            # Get the file path
            project_path = os.path.join("projects", self.current_project)
            file_path = os.path.join(project_path, self.current_file)

        if debug_enabled:
            # Log debug start
            self.debug_widget.log_debug(f"Running file: {file_path}", "important")
            self.debug_widget.add_timing_marker("Code execution started")

            # Set current file in debug widget
            self.debug_widget.set_current_file(file_path)

            # Clear previous variables
            self.debug_widget.clear_variables()

        # Disable run button and show progress
        self.run_button.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.execution_time_label.setVisible(True)
        self.status_bar.showMessage("Running code...")

        try:
            # Create a temporary directory for output capture
            with tempfile.TemporaryDirectory() as temp_dir:
                out_file = os.path.join(temp_dir, "output.txt")

                # Start timing execution
                start_time = time.time()

                # Run the Python file and capture output
                result = os.system(f"python3 \"{file_path}\" > \"{out_file}\" 2>&1")

                # Calculate execution time
                execution_time = time.time() - start_time

                # Read output
                with open(out_file, 'r') as f:
                    output = f.read()

                # Always display output in the Console tab for normal runs
                self.console_widget.display_output(output, execution_time)

                # COMPLETELY DIFFERENT APPROACH: Use a flag to track what tab to show
                show_console = (result == 0 and not debug_enabled)
                show_debug = (result != 0 or debug_enabled)

                # Log information based on execution result
                if result == 0:
                    # Successful execution
                    if debug_enabled:
                        # Log successful execution in debug tab
                        self.debug_widget.log_debug(f"Execution completed in {execution_time:.4f} seconds", "info")
                        self.debug_widget.add_timing_marker("Code execution completed")

                        # Parse output for variable values
                        self.parse_output_for_variables(output, file_path)

                        # Also log output in debug console
                        self.debug_widget.log_debug("Output:", "important")
                        for line in output.splitlines():
                            self.debug_widget.log_debug(line, "debug")

                    # Update status message
                    self.status_bar.showMessage("Code executed successfully", 3000)
                else:
                    # Error execution
                    # Log error in debug console
                    self.debug_widget.log_debug("Error running file:", "error")
                    for line in output.splitlines():
                        self.debug_widget.log_debug(line, "error")
                    self.debug_widget.add_timing_marker("Code execution failed")

                    # Update status message
                    self.status_bar.showMessage("Code execution failed", 3000)

                # Use a timer to switch tabs after everything else is done
                def switch_tabs():
                    if show_console:
                        console_tab_index = self.tab_widget.indexOf(self.console_widget)
                        self.tab_widget.setCurrentIndex(console_tab_index)
                    elif show_debug:
                        debug_tab_index = self.tab_widget.indexOf(self.debug_widget)
                        self.tab_widget.setCurrentIndex(debug_tab_index)

                # Use a timer to ensure the UI has time to update
                QTimer.singleShot(100, switch_tabs)

                # Update execution time display
                self.execution_time_label.setText(f"Execution time: {execution_time:.2f}s")

                # If we used a temporary file, clean it up
                if not (self.current_project and self.current_file):
                    try:
                        os.unlink(file_path)
                    except:
                        pass  # Ignore errors when deleting temp file
        except Exception as e:
            if debug_enabled:
                self.debug_widget.log_debug(f"Error: {str(e)}", "error")
            else:
                QMessageBox.critical(self, "Error", f"Failed to run code: {str(e)}")
        finally:
            # Reset UI state
            self.run_button.setEnabled(True)
            self.progress_bar.setVisible(False)
            self.execution_time_label.setVisible(False)

    def parse_output_for_variables(self, output, file_path):
        """Parse output for variable values and track them in the debug widget."""
        # Look for variable assignments in the output
        # This is a simple implementation that looks for lines like "variable = value"
        for line in output.splitlines():
            # Check for variable assignment pattern
            match = re.search(r'^\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*=\s*(.+)$', line)
            if match:
                var_name = match.group(1)
                var_value = match.group(2).strip()

                # Track the variable
                self.debug_widget.track_variable(var_name, var_value, file_path)

    def save_current_file(self):
        """Save the current file."""
        # In tutorial mode, offer to save as a new file
        if self.in_tutorial_mode:
            reply = QMessageBox.question(
                self,
                "Tutorial Example",
                "This is a tutorial example. Would you like to save it as a project file?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )

            if reply == QMessageBox.StandardButton.Yes:
                # Use save_file_as to create a new file
                self.save_file_as()
                # Exit tutorial mode after saving
                self.exit_tutorial_mode()
            return

        if not self.current_project or not self.current_file:
            QMessageBox.warning(self, "Warning", "No file selected to save")
            return

        project_path = os.path.join("projects", self.current_project)
        file_path = os.path.join(project_path, self.current_file)

        try:
            with open(file_path, 'w') as f:
                f.write(self.code_editor.toPlainText())
            self.status_bar.showMessage(f"File saved: {file_path}", 3000)

            # Only re-run linter if it was previously run
            if self.linting_performed:
                self.code_editor.clear_error_highlights()
                self.lint_code()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save file: {str(e)}")

    def save_file_as(self):
        """Save the current file with a new name."""
        if not self.current_project:
            QMessageBox.warning(self, "Warning", "Please select a project first")
            return

        # Get file name from user
        project_path = os.path.join("projects", self.current_project)
        name, ok = QInputDialog.getText(
            self,
            "Save As",
            "Enter file name:",
            QLineEdit.EchoMode.Normal,
            self.current_file if self.current_file else "new_file.py"
        )

        if not ok or not name:
            return

        file_path = os.path.join(project_path, name)

        # Check if file already exists
        if os.path.exists(file_path) and name != self.current_file:
            reply = QMessageBox.question(
                self,
                "File Exists",
                f"File {name} already exists. Overwrite?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply != QMessageBox.StandardButton.Yes:
                return

        try:
            # Save the file
            with open(file_path, 'w') as f:
                f.write(self.code_editor.toPlainText())

            # Update current file name
            self.current_file = name

            # Update tab title
            self.tab_widget.setTabText(0, name)

            # Refresh file browser to show new file
            self.file_browser.refresh()

            # Update status bar
            self.status_bar.showMessage(f"File saved as: {file_path}", 3000)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save file: {str(e)}")

    def show_settings_dialog(self):
        """Show the settings dialog and apply changes if accepted."""
        dialog = SettingsDialog(self)
        dialog.set_settings(self.settings_manager.settings)

        if dialog.exec() == QDialog.DialogCode.Accepted:
            new_settings = dialog.get_settings()
            self.settings_manager.settings = new_settings
            self.settings_manager.save_settings()

            # Update syntax highlighting colors
            if "syntax_highlighting" in new_settings:
                self.settings_manager.update_highlighting_colors(new_settings["syntax_highlighting"])

            # Apply all settings
            self.apply_settings()

            # Force rehighlighting of all editors
            if hasattr(self, 'highlighter'):
                self.highlighter.update_highlighting_rules()
                self.highlighter.rehighlight()
            if hasattr(self, 'helpers_highlighter'):
                self.helpers_highlighter.update_highlighting_rules()
                self.helpers_highlighter.rehighlight()

    def apply_settings(self):
        """Apply all settings to the application."""
        # Apply browser display settings
        browser_settings = self.settings_manager.get_browser_display_settings()

        # Apply browser settings to project browser
        self.settings_manager.apply_browser_display_settings(self.project_browser)

        # Apply browser settings to file browser
        self.settings_manager.apply_browser_display_settings(self.file_browser)

        # Apply code editor settings
        code_settings = self.settings_manager.get_code_editor_settings()
        self.code_editor.setFont(QFont(code_settings["font_family"], code_settings["font_size"]))
        self.code_editor.setStyleSheet(f"""
            QPlainTextEdit {{
                background-color: {code_settings['background_color']};
                color: {code_settings['text_color']};
                border: none;
                padding: 10px;
                font-family: '{code_settings['font_family']}';
            }}
        """)

        # Apply helper editor settings
        helper_settings = self.settings_manager.get_helper_editor_settings()
        self.helpers_editor.setFont(QFont(helper_settings["font_family"], helper_settings["font_size"]))
        self.helpers_editor.setStyleSheet(f"""
            QPlainTextEdit {{
                background-color: {helper_settings['background_color']};
                color: {helper_settings['text_color']};
                border: none;
                padding: 10px;
                font-family: '{helper_settings['font_family']}';
            }}
        """)

        # Apply template code preview settings
        if hasattr(self, 'template_code_preview'):
            self.settings_manager.apply_templates_editor_settings(self.template_code_preview)

        # Apply data files settings
        if hasattr(self, 'data_files_dialog'):
            # Find the preview text editor in the data files dialog
            if hasattr(self.data_files_dialog, 'preview_text'):
                self.settings_manager.apply_data_files_settings(self.data_files_dialog.preview_text)

        # Apply console settings
        if hasattr(self, 'console_widget'):
            # Use the same settings as the data files for the console
            console_settings = self.settings_manager.get_data_files_settings()
            self.console_widget.apply_settings(console_settings)

        # Apply debug settings
        if hasattr(self, 'debug_widget'):
            # Use the same settings as the console for the debug tab
            debug_settings = self.settings_manager.get_data_files_settings()
            self.debug_widget.apply_settings(debug_settings)

        # Apply syntax highlighting
        syntax_settings = self.settings_manager.get_syntax_highlighting_settings()
        self.code_editor.document().setDefaultFont(QFont(code_settings["font_family"], code_settings["font_size"]))

        # Update syntax highlighter with new colors
        if hasattr(self, 'highlighter'):
            self.highlighter.update_highlighting_rules()
            self.highlighter.rehighlight()
        if hasattr(self, 'helpers_highlighter'):
            self.helpers_highlighter.update_highlighting_rules()
            self.helpers_highlighter.rehighlight()

    def add_helper_file(self):
        """Add a new helper file."""
        # Get filename from user
        filename, ok = QInputDialog.getText(
            self,
            "Add Helper File",
            "Enter filename (e.g., gpf.py):",
            QLineEdit.EchoMode.Normal,
            "gpf.py"
        )

        if ok and filename:
            if not filename.endswith('.py'):
                filename += '.py'

            # Create the helper file
            if self.helper_manager.create_helper_file(filename):
                # Load the file into the editor
                self.helper_manager.load_helper_file(filename)
                # Refresh the helper files list
                self.refresh_helper_files()
                # Switch to helpers tab
                self.tab_widget.setCurrentIndex(1)
            else:
                QMessageBox.critical(self, "Error", "Failed to create helper file")

    def delete_helper_file(self):
        """Delete the selected helper file."""
        current_item = self.helper_files_list.currentItem()
        if current_item is None:
            QMessageBox.warning(self, "Warning", "Please select a helper file to delete")
            return

        filename = current_item.text()
        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to delete {filename}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            if self.helper_manager.delete_helper_file(filename):
                self.refresh_helper_files()
                self.helpers_editor.clear()
            else:
                QMessageBox.critical(self, "Error", "Failed to delete helper file")

    def test_helper_function(self):
        """Test a function from the current helper file."""
        if not self.helper_manager.current_file:
            QMessageBox.warning(self, "Warning", "Please open a helper file first")
            return

        dialog = HelperTestDialog(self)
        dialog.exec()

    def save_current_helper_file(self):
        """Save the current helper file."""
        if not self.helper_manager.current_file:
            QMessageBox.warning(self, "Warning", "No helper file is currently open")
            return

        content = self.helpers_editor.toPlainText()
        if self.helper_manager.save_helper_file(content):
            self.status_bar.showMessage("Helper file saved successfully", 3000)
        else:
            QMessageBox.critical(self, "Error", "Failed to save helper file")

    def load_shared_helper_file(self):
        """Load a helper file into the editor."""
        files = self.helper_manager.list_helper_files()
        if not files:
            QMessageBox.information(self, "Info", "No helper files available")
            return

        filename, ok = QInputDialog.getItem(
            self,
            "Load Helper File",
            "Select a helper file:",
            files,
            0,
            False
        )

        if ok and filename:
            if self.helper_manager.load_helper_file(filename):
                self.helpers_editor.setPlainText(self.helper_manager.current_content)
                # Switch to helpers tab
                self.tab_widget.setCurrentIndex(1)
            else:
                QMessageBox.critical(self, "Error", "Failed to load helper file")

    def refresh_helper_files(self):
        """Refresh the helper files list."""
        self.helper_files_list.clear()
        files = self.helper_manager.list_helper_files()
        self.helper_files_list.addItems(files)

    def on_helper_file_selected(self, current, previous):
        """Handle helper file selection."""
        if current is None:
            return

        filename = current.text()
        if self.helper_manager.load_helper_file(filename):
            self.helpers_editor.setPlainText(self.helper_manager.current_content)

    def insert_helper_import(self):
        """Insert import statement for the current helper file."""
        current_item = self.helper_files_list.currentItem()
        if current_item is None:
            QMessageBox.warning(self, "Warning", "Please select a helper file first")
            return

        filename = current_item.text()
        import_stmt = self.helper_manager.get_import_statement(filename)
        if import_stmt:
            self.code_editor.insertPlainText(import_stmt + "\n")
            # Switch to editor tab
            self.tab_widget.setCurrentIndex(0)
        else:
            QMessageBox.critical(self, "Error", "Failed to generate import statement")

    # Terminal methods
    def toggle_terminal(self):
        """Show or hide the terminal panel."""
        if self.terminal_widget.isVisible():
            self.terminal_widget.setVisible(False)
        else:
            self.terminal_widget.setVisible(True)
            # Start terminal if it's not running
            if not self.terminal_widget.is_running:
                self.start_terminal()
            # Focus on input
            self.terminal_widget.input.setFocus()

    def start_terminal(self):
        """Start the terminal with the current project directory."""
        # Get current project path if available
        if self.current_project:
            working_dir = os.path.join(os.getcwd(), "projects", self.current_project)
        else:
            working_dir = os.getcwd()

        # Start the terminal
        self.terminal_widget.start(working_dir)
        self.status_bar.showMessage(f"Terminal started", 3000)

    def on_terminal_finished(self, exit_code, message):
        """Handle terminal process finishing."""
        self.status_bar.showMessage(message, 3000)

    def on_debug_command(self, command, result):
        """Handle debug commands from the debug widget."""
        if command == "start":
            # Run the current file with debug enabled
            self.run_current_file()

        elif command == "clear":
            # Clear debug output
            self.debug_widget.clear_debug_output()

        elif command == "stop":
            self.status_bar.showMessage("Debug session ended", 3000)



    def run_in_terminal(self):
        """Run the current file in the embedded terminal."""
        if not self.current_project or not self.current_file:
            QMessageBox.warning(self, "Warning", "No file selected to run")
            return

        # Save the file first
        self.save_current_file()

        # Get the file path - for the terminal, we only need the filename
        # since we're already in the project directory
        file_path = self.current_file

        # Make sure terminal is visible
        was_hidden = not self.terminal_widget.isVisible()
        self.terminal_widget.setVisible(True)

        # If terminal was hidden, we need to give it time to start
        if was_hidden:
            # Start the terminal with the project directory
            if self.current_project:
                working_dir = os.path.join(os.getcwd(), "projects", self.current_project)
            else:
                working_dir = os.getcwd()

            self.terminal_widget.start(working_dir)
            # Process events to update UI
            QApplication.processEvents()
            # Give the terminal time to fully initialize
            QTimer.singleShot(500, lambda: self.terminal_widget.run_command(f"python3 \"{file_path}\""))
        else:
            # Terminal is already running, just execute the command
            self.terminal_widget.run_command(f"python3 \"{file_path}\"")

        # Focus on terminal input
        self.terminal_widget.input.setFocus()

    def code_needs_input(self, code_content):
        """Check if the code contains input() calls that would require user interaction."""
        import re

        # Look for input() function calls
        # This regex looks for input( with optional whitespace and parameters
        input_pattern = r'\binput\s*\('

        # Check for input() calls
        if re.search(input_pattern, code_content):
            return True

        # Could add more sophisticated detection here if needed
        # For example, checking for raw_input() in Python 2 style code

        return False

    def run_interactive_code(self, code_content):
        """Run code that requires user input using the interactive console."""
        import tempfile

        # In tutorial mode, we always use a temporary file
        if self.in_tutorial_mode or not (self.current_project and self.current_file):
            # Create a temporary file in the system temp directory
            with tempfile.NamedTemporaryFile(suffix='.py', delete=False) as temp_file:
                temp_file.write(code_content.encode('utf-8'))
                file_path = temp_file.name

                # In tutorial mode, show a message that this is a tutorial example
                if self.in_tutorial_mode:
                    self.status_bar.showMessage("Running interactive tutorial example", 3000)
        else:
            # Regular project file - save it first
            self.save_current_file()
            # Get the file path
            project_path = os.path.join("projects", self.current_project)
            file_path = os.path.join(project_path, self.current_file)

        # Check if debug is enabled
        debug_enabled = hasattr(self, 'debug_widget') and self.debug_widget.debug_enabled_checkbox.isChecked()

        if debug_enabled:
            # Log debug start
            self.debug_widget.log_debug(f"Running interactive file: {file_path}", "important")
            self.debug_widget.add_timing_marker("Interactive code execution started")

            # Set current file in debug widget
            self.debug_widget.set_current_file(file_path)

            # Clear previous variables
            self.debug_widget.clear_variables()

        # Disable run button and show progress
        self.run_button.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.execution_time_label.setVisible(True)
        self.status_bar.showMessage("Running interactive code...")

        # Connect to console completion signal
        self.console_widget.executionFinished.connect(self.on_interactive_execution_finished)

        # Start interactive execution in console
        self.console_widget.run_interactive_code(file_path)

        # Switch to console tab to show the interactive execution
        console_tab_index = self.tab_widget.indexOf(self.console_widget)
        self.tab_widget.setCurrentIndex(console_tab_index)

        # Store file path for cleanup if it's temporary
        if not (self.current_project and self.current_file):
            self.temp_file_path = file_path
        else:
            self.temp_file_path = None

    def on_interactive_execution_finished(self, exit_code, output, execution_time):
        """Handle completion of interactive code execution."""
        # Disconnect the signal to avoid multiple connections
        self.console_widget.executionFinished.disconnect(self.on_interactive_execution_finished)

        # Check if debug is enabled
        debug_enabled = hasattr(self, 'debug_widget') and self.debug_widget.debug_enabled_checkbox.isChecked()

        # Log information based on execution result
        if exit_code == 0:
            # Successful execution
            if debug_enabled:
                # Log successful execution in debug tab
                self.debug_widget.log_debug(f"Interactive execution completed in {execution_time:.4f} seconds", "info")
                self.debug_widget.add_timing_marker("Interactive code execution completed")

                # Also log output in debug console
                self.debug_widget.log_debug("Output:", "important")
                for line in output.splitlines():
                    self.debug_widget.log_debug(line, "debug")

            # Update status message
            self.status_bar.showMessage("Interactive code executed successfully", 3000)
        else:
            # Error execution
            if debug_enabled:
                # Log error in debug console
                self.debug_widget.log_debug("Error running interactive file:", "error")
                for line in output.splitlines():
                    self.debug_widget.log_debug(line, "error")
                self.debug_widget.add_timing_marker("Interactive code execution failed")

            # Update status message
            self.status_bar.showMessage("Interactive code execution failed", 3000)

        # Update execution time display
        self.execution_time_label.setText(f"Execution time: {execution_time:.2f}s")

        # Clean up temporary file if used
        if hasattr(self, 'temp_file_path') and self.temp_file_path:
            try:
                import os
                os.unlink(self.temp_file_path)
            except:
                pass  # Ignore errors when deleting temp file
            self.temp_file_path = None

        # Reset UI state
        self.run_button.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.execution_time_label.setVisible(False)

    def indent_text(self):
        """Indent the selected text by 4 spaces."""
        # Get the active editor based on current tab
        current_tab = self.tab_widget.currentIndex()
        if current_tab == 0:
            editor = self.code_editor
        elif current_tab == 1:
            editor = self.helpers_editor
        elif current_tab == 2:
            # Check if we're in template editor and it's not read-only
            if hasattr(self, 'template_code_preview') and not self.template_code_preview.isReadOnly():
                editor = self.template_code_preview
            else:
                return  # Template editor is read-only or not available
        else:
            return  # Not in an editor tab

        cursor = editor.textCursor()
        if cursor.hasSelection():
            # Get the start and end positions
            start = cursor.selectionStart()
            end = cursor.selectionEnd()

            # Get the start and end blocks
            cursor.setPosition(start)
            start_block = cursor.blockNumber()
            cursor.setPosition(end)
            end_block = cursor.blockNumber()

            # Start an edit block to make this a single undo action
            cursor.beginEditBlock()

            # Go through each line in the selection from top to bottom
            for line_num in range(start_block, end_block + 1):
                # Get the block for this line
                block = editor.document().findBlockByNumber(line_num)
                if not block.isValid():
                    continue

                # Create cursor for this block
                line_cursor = QTextCursor(block)
                line_cursor.movePosition(QTextCursor.MoveOperation.StartOfBlock)

                # Insert 4 spaces at the beginning of the line
                line_cursor.insertText("    ")

            # End the edit block
            cursor.endEditBlock()
        else:
            # If no selection, just insert 4 spaces at cursor position
            cursor.insertText("    ")

    def dedent_text(self):
        """Dedent the selected text by 4 spaces."""
        # Get the active editor based on current tab
        current_tab = self.tab_widget.currentIndex()
        if current_tab == 0:
            editor = self.code_editor
        elif current_tab == 1:
            editor = self.helpers_editor
        elif current_tab == 2:
            # Check if we're in template editor and it's not read-only
            if hasattr(self, 'template_code_preview') and not self.template_code_preview.isReadOnly():
                editor = self.template_code_preview
            else:
                return  # Template editor is read-only or not available
        else:
            return  # Not in an editor tab

        cursor = editor.textCursor()
        if cursor.hasSelection():
            # Get the start and end positions
            start = cursor.selectionStart()
            end = cursor.selectionEnd()

            # Get the start and end blocks
            cursor.setPosition(start)
            start_block = cursor.blockNumber()
            cursor.setPosition(end)
            end_block = cursor.blockNumber()

            # Start an edit block to make this a single undo action
            cursor.beginEditBlock()

            # Go through each line in the selection from bottom to top
            # This prevents position shifts from affecting subsequent lines
            for line_num in range(end_block, start_block - 1, -1):
                # Get the block for this line
                block = editor.document().findBlockByNumber(line_num)
                if not block.isValid():
                    continue

                # Create cursor for this block
                line_cursor = QTextCursor(block)
                line_cursor.movePosition(QTextCursor.MoveOperation.StartOfBlock)

                # Check if the line starts with spaces
                line_text = block.text()
                spaces_to_remove = min(4, len(line_text) - len(line_text.lstrip(' ')))

                if spaces_to_remove > 0:
                    # Select the spaces to remove
                    line_cursor.movePosition(QTextCursor.MoveOperation.Right,
                                            QTextCursor.MoveMode.KeepAnchor,
                                            spaces_to_remove)
                    # Remove them
                    line_cursor.removeSelectedText()

            # End the edit block
            cursor.endEditBlock()
        else:
            # If no selection, dedent current line
            cursor.movePosition(QTextCursor.MoveOperation.StartOfLine)

            # Get line text and check for leading spaces
            line_text = cursor.block().text()
            spaces_to_remove = min(4, len(line_text) - len(line_text.lstrip(' ')))

            if spaces_to_remove > 0:
                # Select the spaces to remove
                cursor.movePosition(QTextCursor.MoveOperation.Right,
                                  QTextCursor.MoveMode.KeepAnchor,
                                  spaces_to_remove)
                # Remove them
                cursor.removeSelectedText()

    def show_welcome_dialog(self):
        """Show welcome dialog for first-time users."""
        welcome_text = """
        <h2>Welcome to PyDE - Python Development Environment</h2>
        <p>This application helps you develop Python programs with a modern editor interface.</p>

        <h3>Getting Started:</h3>
        <ol>
            <li>Create a new project or select an existing one</li>
            <li>Create or open Python files in your project</li>
            <li>Write your code in the editor</li>
            <li>Click "Run Code" to execute your program</li>
            <li>Use the terminal for more advanced operations</li>
        </ol>

        <h3>Features:</h3>
        <ul>
            <li>Syntax highlighting for better code readability</li>
            <li>Integrated terminal for running commands</li>
            <li>Project-based file organization</li>
            <li>Code templates for common patterns</li>
            <li>Run Python files with output capture</li>
        </ul>

        <p>Click "OK" to start coding!</p>
        """

        msg = QMessageBox()
        msg.setWindowTitle("Welcome")
        msg.setTextFormat(Qt.TextFormat.RichText)
        msg.setText(welcome_text)
        msg.exec()

    def show_about_dialog(self):
        """Show the About dialog."""
        about_text = """
        <h2>PyDE - Python Development Environment</h2>
        <p>Version 1.0</p>
        <p>A lightweight editor for Python development.</p>
        <p>© 2024 Chuck Finch</p>
        <p>Fragillidae Software</p>
        <p>All rights reserved.</p>
        """

        msg = QMessageBox()
        msg.setWindowTitle("About PyDE")
        msg.setTextFormat(Qt.TextFormat.RichText)
        msg.setText(about_text)
        msg.setIconPixmap(QPixmap("Pyde.png").scaled(64, 64, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        msg.exec()

    def show_info_dialog(self):
        """Show the Info dialog with USER_GUIDE.md contents."""
        try:
            with open("USER_GUIDE.md", "r") as f:
                guide_content = f.read()
        except FileNotFoundError:
            guide_content = "USER_GUIDE.md file not found."

        dialog = QDialog(self)
        dialog.setWindowTitle("PyDE User Guide")
        dialog.setMinimumSize(800, 600)

        layout = QVBoxLayout(dialog)

        # Create a text edit widget with markdown support
        text_edit = QTextEdit()
        text_edit.setReadOnly(True)
        text_edit.setMarkdown(guide_content)  # Use setMarkdown instead of setPlainText
        text_edit.setStyleSheet("""
            QTextEdit {
                background-color: #1E1E1E;
                color: #D4D4D4;
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 12px;
                line-height: 1.5;
                padding: 10px;
            }
        """)
        layout.addWidget(text_edit)

        # Add a close button
        close_button = QPushButton("Close")
        close_button.setStyleSheet("""
            QPushButton {
                background-color: #0078D7;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #1084E3;
            }
            QPushButton:pressed {
                background-color: #006CC1;
            }
        """)
        close_button.clicked.connect(dialog.accept)
        layout.addWidget(close_button)

        dialog.exec()

    def show_tutorials_dialog(self):
        """Show the tutorials dialog with a list of available tutorials."""
        from tutorial_dialog import TutorialDialog
        from PyQt6.QtWidgets import QListWidgetItem  # Import QListWidgetItem explicitly

        tutorial_dialog = TutorialDialog(self)
        # Show dialog with available tutorials
        available_tutorials = tutorial_dialog.tutorial_manager.load_all_tutorials()

        if not available_tutorials:
            QMessageBox.information(self, "Tutorials", "No tutorials found.")
            return

        # Create a dialog to select a tutorial
        dialog = QDialog(self)
        dialog.setWindowTitle("Choose a Tutorial")
        dialog.setMinimumWidth(500)
        dialog.setMinimumHeight(400)
        layout = QVBoxLayout()

        # Add description label
        description_label = QLabel("Select a tutorial to learn about PyDE and Python programming:")
        layout.addWidget(description_label)

        # Create list widget for tutorials
        list_widget = QListWidget()
        list_widget.setStyleSheet("""
            QListWidget {
                background-color: #1E1E1E;
                color: #D4D4D4;
                border: none;
                padding: 5px;
            }
            QListWidget::item {
                padding: 5px;
                border-bottom: 1px solid #333;
            }
            QListWidget::item:selected {
                background-color: #0078D7;
            }
        """)

        # Add tutorials to list with title and description
        for name, tutorial in available_tutorials.items():
            title = tutorial.get("title", name)
            description = tutorial.get("description", "")
            difficulty = tutorial.get("difficulty", "")

            # Create display text
            display_text = f"{title}"
            if difficulty:
                display_text += f" ({difficulty})"

            item = QListWidgetItem(display_text)  # Corrected usage
            item.setData(Qt.ItemDataRole.UserRole, name)  # Store the tutorial name

            # Add description as tooltip if available
            if description:
                item.setToolTip(description)

            list_widget.addItem(item)

        layout.addWidget(list_widget)

        # Add tutorial description display
        description_display = QLabel("Select a tutorial to see its description")
        description_display.setWordWrap(True)
        description_display.setStyleSheet("background-color: #2D2D2D; padding: 10px; border-radius: 5px;")
        description_display.setMinimumHeight(60)
        layout.addWidget(description_display)

        # Connect selection change to update description
        def on_selection_changed():
            selected_item = list_widget.currentItem()
            if selected_item:
                tutorial_name = selected_item.data(Qt.ItemDataRole.UserRole)
                tutorial = available_tutorials.get(tutorial_name, {})
                desc = tutorial.get("description", "")
                if desc:
                    description_display.setText(desc)
                else:
                    description_display.setText("No description available")

        list_widget.itemSelectionChanged.connect(on_selection_changed)

        # Add buttons
        button_layout = QHBoxLayout()
        start_button = QPushButton("Start Tutorial")
        cancel_button = QPushButton("Cancel")
        button_layout.addWidget(start_button)
        button_layout.addWidget(cancel_button)
        layout.addLayout(button_layout)

        # Connect buttons
        start_button.clicked.connect(dialog.accept)
        cancel_button.clicked.connect(dialog.reject)

        dialog.setLayout(layout)

        # Select the first item by default
        if list_widget.count() > 0:
            list_widget.setCurrentRow(0)
            on_selection_changed()  # Update description for initial selection

        if dialog.exec() == QDialog.DialogCode.Accepted:
            selected_item = list_widget.currentItem()
            if selected_item:
                # Get tutorial name from the item's user data
                tutorial_name = selected_item.data(Qt.ItemDataRole.UserRole)
                # Start the selected tutorial
                tutorial_dialog.start_tutorial(tutorial_name)

    def verify_tutorial_password(self):
        """Verify the tutorial editor password."""
        # Get the tutorial password from settings or use default
        tutorial_password = self.settings_manager.settings.get('tutorial_password', 'fragillidae')

        # Create password dialog
        password_dialog = QDialog(self)
        password_dialog.setWindowTitle("Tutorial Editor Password")
        password_dialog.setMinimumWidth(300)

        # Create layout
        layout = QVBoxLayout(password_dialog)

        # Add descriptive label
        layout.addWidget(QLabel("Enter password to access the Tutorial Editor:"))

        # Password input with show/hide button
        password_layout = QHBoxLayout()
        password_layout.addWidget(QLabel("Password:"))
        password_input = QLineEdit()
        password_input.setEchoMode(QLineEdit.EchoMode.Password)
        password_layout.addWidget(password_input)

        # Add show/hide button
        show_button = QPushButton("Show")
        show_button.setCheckable(True)
        def toggle_password(checked):
            if checked:
                password_input.setEchoMode(QLineEdit.EchoMode.Normal)
                show_button.setText("Hide")
            else:
                password_input.setEchoMode(QLineEdit.EchoMode.Password)
                show_button.setText("Show")
        show_button.toggled.connect(toggle_password)
        password_layout.addWidget(show_button)

        layout.addLayout(password_layout)

        # Add buttons
        button_layout = QHBoxLayout()
        ok_button = QPushButton("OK")
        cancel_button = QPushButton("Cancel")
        button_layout.addWidget(ok_button)
        button_layout.addWidget(cancel_button)
        layout.addLayout(button_layout)

        # Connect buttons
        ok_button.clicked.connect(password_dialog.accept)
        cancel_button.clicked.connect(password_dialog.reject)

        # Show dialog and check password
        if password_dialog.exec() == QDialog.DialogCode.Accepted:
            entered_password = password_input.text()
            return entered_password == tutorial_password

        return False

    def show_tutorial_editor_dialog(self):
        """Show the tutorial editor dialog."""
        # Verify password before showing the editor
        if self.verify_tutorial_password():
            from tutorial_editor_dialog import TutorialEditorDialog
            dialog = TutorialEditorDialog(self)
            dialog.exec()
        else:
            QMessageBox.warning(self, "Access Denied", "Incorrect password")

    def handle_tab_change(self, index):
        """Handle tab changes."""
        # If switching to the templates tab, reload templates
        if index == 2:
            self.load_templates()

        # Get the tab widget at the current index
        current_tab = self.tab_widget.widget(index)

        # If switching to the console tab, apply settings
        if current_tab == self.console_widget:
            # Apply console settings
            console_settings = self.settings_manager.get_data_files_settings()
            self.console_widget.apply_settings(console_settings)

        # If switching to the debug tab, apply settings
        elif current_tab == self.debug_widget:
            # Apply debug settings
            debug_settings = self.settings_manager.get_data_files_settings()
            self.debug_widget.apply_settings(debug_settings)

    def show_template_details(self, current, previous):
        """Show the details of the selected template."""
        if current is None:
            return

        # Get the template name from the list item
        template_name = current.text()

        # Find the template key that matches this name
        templates = self.templates_manager.load_templates()
        template_key = None
        for key, template in templates.items():
            if template["name"] == template_name:
                template_key = key
                break

        if template_key:
            template = templates[template_key]
            self.template_description_label.setText(template["description"])
            self.template_code_preview.setPlainText(template["code"])

    def create_new_template(self):
        """Create a new template."""
        dialog = TemplateEditorDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            # Reload templates to show the new one
            self.load_templates()

    def insert_template(self):
        """Insert the selected template into the code editor."""
        current_item = self.templates_list.currentItem()
        if current_item is None:
            QMessageBox.warning(self, "Warning", "Please select a template first")
            return

        # Get the template name from the list item
        template_name = current_item.text()

        # Find the template key that matches this name
        templates = self.templates_manager.load_templates()
        template_key = None
        for key, template in templates.items():
            if template["name"] == template_name:
                template_key = key
                break

        if template_key:
            template = templates[template_key]
            self.code_editor.insertPlainText(template["code"])
            # Switch to the editor tab
            self.tab_widget.setCurrentIndex(0)
        else:
            QMessageBox.warning(self, "Warning", "Could not find the selected template")

    def load_templates(self):
        """Load templates into the templates list."""
        templates = self.templates_manager.load_templates()

        self.templates_list.clear()
        for name, template in templates.items():
            self.templates_list.addItem(template["name"])

    def open_data_file(self):
        """Open a data file for viewing and editing."""
        if not self.current_project:
            QMessageBox.warning(self, "Warning", "Please select a project first")
            return

        # Get file path from user
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Data File",
            os.path.join("projects", self.current_project),
            "Data Files (*.txt *.csv *.json *.xml);;All Files (*.*)"
        )

        if file_path:
            self.data_files_dialog.data_manager.open_file(file_path)

    def save_data_file(self):
        """Save the current data file."""
        self.data_files_dialog.save_file()

    def insert_data_loading_code(self):
        """Insert code template for loading the current data file."""
        self.data_files_dialog.insert_data_code()

    def exit_tutorial_mode(self):
        """Exit tutorial mode and restore previous file if available."""
        if not self.in_tutorial_mode:
            return

        self.in_tutorial_mode = False

        # Restore previous file if it exists
        if self.prev_project and self.prev_file:
            self.current_project = self.prev_project
            self.current_file = self.prev_file

            # Try to reload the previous file
            project_path = os.path.join("projects", self.current_project)
            file_path = os.path.join(project_path, self.current_file)

            if os.path.isfile(file_path):
                self.load_file_from_path(file_path)

        # Reset tutorial flags
        self.prev_project = None
        self.prev_file = None

    def rename_project(self):
        """Rename the currently selected project."""
        if not self.current_project:
            QMessageBox.warning(self, "Warning", "Please select a project to rename")
            return

        # Get new name from user
        new_name, ok = QInputDialog.getText(
            self,
            "Rename Project",
            "Enter new project name:",
            QLineEdit.EchoMode.Normal,
            self.current_project
        )

        # Validate input
        if not ok or not new_name or new_name == self.current_project:
            return

        # Check if project with new name already exists
        projects_dir = "projects"
        new_project_path = os.path.join(projects_dir, new_name)
        if os.path.exists(new_project_path):
            QMessageBox.warning(self, "Warning", f"A project with name '{new_name}' already exists")
            return

        # Rename the project directory
        old_project_path = os.path.join(projects_dir, self.current_project)
        try:
            # Rename directory
            os.rename(old_project_path, new_project_path)

            # Update current project name
            old_project_name = self.current_project
            self.current_project = new_name

            # Update status bar
            self.status_bar.showMessage(f"Project renamed from '{old_project_name}' to '{new_name}'", 3000)

            # Refresh the project list and select the renamed project
            self.refresh_projects()

            # Select the renamed project
            for i in range(self.project_browser.count()):
                if self.project_browser.item(i).text() == new_name:
                    self.project_browser.setCurrentRow(i)
                    break
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to rename project: {str(e)}")
            # Revert current project name in case of error
            self.current_project = old_project_path

    def clear_editor(self):
        """Clear the editor and reset the current file."""
        # Check if there's unsaved content and ask for confirmation if needed
        if self.current_file and self.code_editor.document().isModified():
            reply = QMessageBox.question(
                self,
                "Unsaved Changes",
                "You have unsaved changes. Are you sure you want to clear the editor?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply != QMessageBox.StandardButton.Yes:
                return

        # Exit tutorial mode if we're in it
        if self.in_tutorial_mode:
            self.exit_tutorial_mode()

        # Clear the editor and reset file reference
        self.code_editor.clear()
        self.code_editor.document().setModified(False)
        self.current_file = None

        # Set tab title to indicate scratch mode
        self.tab_widget.setTabText(0, "Scratch")

        # Make sure we're on the editor tab
        self.tab_widget.setCurrentIndex(0)

        # Update status bar
        self.status_bar.showMessage("Editor cleared - Scratch mode active", 3000)

    def format_code(self):
        """Format the current code using black."""
        try:
            # Get the current code
            code = self.code_editor.toPlainText()
            if not code.strip():
                return

            # Create a temporary file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as temp_file:
                temp_file.write(code)
                temp_file_path = temp_file.name

            # Run black on the temporary file
            result = subprocess.run(['black', temp_file_path], capture_output=True, text=True)

            if result.returncode == 0:
                # Read the formatted code
                with open(temp_file_path, 'r') as f:
                    formatted_code = f.read()

                # Update the editor
                self.code_editor.setPlainText(formatted_code)
                self.status_bar.showMessage("Code formatted successfully", 3000)
            else:
                QMessageBox.warning(self, "Formatting Error",
                                  f"Failed to format code:\n{result.stderr}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to format code: {str(e)}")
        finally:
            # Clean up temporary file
            try:
                os.unlink(temp_file_path)
            except:
                pass

    def lint_code(self):
        """Lint the current code using pylint."""
        try:
            # Get the current code
            code = self.code_editor.toPlainText()
            if not code.strip():
                return

            # Create a temporary file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as temp_file:
                temp_file.write(code)
                temp_file_path = temp_file.name

            # Run pylint on the temporary file
            result = subprocess.run(['pylint', temp_file_path], capture_output=True, text=True)

            # Clear previous error highlights
            self.code_editor.clear_error_highlights()

            if result.returncode != 0:
                # Parse pylint output for line numbers and messages
                for line in result.stdout.splitlines():
                    if ':' in line:
                        try:
                            # Parse the line number and message
                            parts = line.split(':')
                            if len(parts) >= 3:
                                line_num = int(parts[1])
                                message = ':'.join(parts[2:]).strip()

                                # Highlight the line with the error
                                self.code_editor.highlight_error_line(line_num, message)
                        except (ValueError, IndexError):
                            continue

                # Show a brief summary in the status bar
                self.status_bar.showMessage("Linting found issues - right-click lines for details", 2000)
            else:
                self.status_bar.showMessage("Code passed linting checks", 2000)

            # Set flag that linting was performed
            self.linting_performed = True

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to lint code: {str(e)}")
        finally:
            # Clean up temporary file
            try:
                os.unlink(temp_file_path)
            except:
                pass

    def on_helper_file_opened(self, file_path, content):
        """Handle helper file opened signal."""
        self.helpers_editor.setPlainText(content)
        self.status_bar.showMessage(f"Loaded helper file: {os.path.basename(file_path)}", 3000)

    def on_helper_file_saved(self, file_path):
        """Handle helper file saved signal."""
        self.status_bar.showMessage(f"Saved helper file: {os.path.basename(file_path)}", 3000)

    def on_helper_error(self, error_message):
        """Handle helper error signal."""
        QMessageBox.critical(self, "Error", error_message)

    def get_current_editor(self):
        """Get the currently active editor based on the current tab."""
        current_tab = self.tab_widget.currentIndex()
        if current_tab == 0:  # Editor tab
            return self.code_editor
        elif current_tab == 1:  # Helper Files tab
            return self.helpers_editor
        elif current_tab == 2:  # Code Templates tab
            # Only return template editor if it's not read-only
            if hasattr(self, 'template_code_preview') and not self.template_code_preview.isReadOnly():
                return self.template_code_preview
        return None

    def show_find_dialog(self):
        """Show the find dialog."""
        editor = self.get_current_editor()
        if not editor:
            return

        # Close find/replace widget if open
        if self.find_replace_widget and self.find_replace_widget.isVisible():
            self.find_replace_widget.close_search()

        # Create or show find widget
        if not self.search_widget:
            self.search_widget = SearchWidget(self, show_replace=False)
            self.search_widget.closed.connect(self.on_search_closed)

            # Insert the search widget above the tab widget
            layout = self.tab_widget.parent().layout()
            layout.insertWidget(0, self.search_widget)

        self.search_widget.set_target_editor(editor)
        self.search_widget.show_and_focus()

    def show_find_replace_dialog(self):
        """Show the find and replace dialog."""
        editor = self.get_current_editor()
        if not editor:
            return

        # Close find widget if open
        if self.search_widget and self.search_widget.isVisible():
            self.search_widget.close_search()

        # Create or show find/replace widget
        if not self.find_replace_widget:
            self.find_replace_widget = SearchWidget(self, show_replace=True)
            self.find_replace_widget.closed.connect(self.on_find_replace_closed)

            # Insert the search widget above the tab widget
            layout = self.tab_widget.parent().layout()
            layout.insertWidget(0, self.find_replace_widget)

        self.find_replace_widget.set_target_editor(editor)
        self.find_replace_widget.show_and_focus()

    def find_next(self):
        """Find the next occurrence."""
        if self.search_widget and self.search_widget.isVisible():
            self.search_widget.find_next()
        elif self.find_replace_widget and self.find_replace_widget.isVisible():
            self.find_replace_widget.find_next()

    def find_previous(self):
        """Find the previous occurrence."""
        if self.search_widget and self.search_widget.isVisible():
            self.search_widget.find_previous()
        elif self.find_replace_widget and self.find_replace_widget.isVisible():
            self.find_replace_widget.find_previous()

    def on_search_closed(self):
        """Handle search widget being closed."""
        if self.search_widget:
            self.search_widget.hide()

    def on_find_replace_closed(self):
        """Handle find/replace widget being closed."""
        if self.find_replace_widget:
            self.find_replace_widget.hide()

    def apply_theme(self, theme):
        """Apply light or dark theme to the application."""
        app = QApplication.instance()
        palette = app.palette()

        if theme == "light":
            # Light theme colors
            palette.setColor(palette.ColorRole.Window, QColor(240, 240, 240))
            palette.setColor(palette.ColorRole.WindowText, QColor(0, 0, 0))
            palette.setColor(palette.ColorRole.Base, QColor(255, 255, 255))
            palette.setColor(palette.ColorRole.AlternateBase, QColor(245, 245, 245))
            palette.setColor(palette.ColorRole.ToolTipBase, QColor(255, 255, 255))
            palette.setColor(palette.ColorRole.ToolTipText, QColor(0, 0, 0))
            palette.setColor(palette.ColorRole.Text, QColor(0, 0, 0))
            palette.setColor(palette.ColorRole.Button, QColor(240, 240, 240))
            palette.setColor(palette.ColorRole.ButtonText, QColor(0, 0, 0))
            palette.setColor(palette.ColorRole.BrightText, QColor(255, 0, 0))
            palette.setColor(palette.ColorRole.Link, QColor(0, 0, 255))
            palette.setColor(palette.ColorRole.Highlight, QColor(0, 120, 215))
            palette.setColor(palette.ColorRole.HighlightedText, QColor(255, 255, 255))
        else:
            # Dark theme colors
            palette.setColor(palette.ColorRole.Window, QColor(53, 53, 53))
            palette.setColor(palette.ColorRole.WindowText, Qt.GlobalColor.white)
            palette.setColor(palette.ColorRole.Base, QColor(25, 25, 25))
            palette.setColor(palette.ColorRole.AlternateBase, QColor(53, 53, 53))
            palette.setColor(palette.ColorRole.ToolTipBase, Qt.GlobalColor.white)
            palette.setColor(palette.ColorRole.ToolTipText, Qt.GlobalColor.white)
            palette.setColor(palette.ColorRole.Text, Qt.GlobalColor.white)
            palette.setColor(palette.ColorRole.Button, QColor(53, 53, 53))
            palette.setColor(palette.ColorRole.ButtonText, Qt.GlobalColor.white)
            palette.setColor(palette.ColorRole.BrightText, Qt.GlobalColor.red)
            palette.setColor(palette.ColorRole.Link, QColor(42, 130, 218))
            palette.setColor(palette.ColorRole.Highlight, QColor(42, 130, 218))
            palette.setColor(palette.ColorRole.HighlightedText, Qt.GlobalColor.black)

        app.setPalette(palette)

        # Update the theme in settings
        if hasattr(self, 'settings_manager'):
            settings = self.settings_manager.get_settings()
            settings['app_theme'] = theme
            self.settings_manager.set_settings(settings)
            self.settings_manager.save_settings()

        # Apply settings to refresh editor colors
        self.apply_settings()

    def show_analysis_tab(self):
        """Show the SCAT Analysis tab."""
        # Find the Analysis tab index
        for i in range(self.tab_widget.count()):
            if self.tab_widget.tabText(i) == "Analysis":
                self.tab_widget.setCurrentIndex(i)
                break

    def _center_window(self):
        """Center the window on the screen"""
        # Get the screen geometry
        screen = QApplication.primaryScreen().geometry()

        # Get the window geometry
        window_geometry = self.frameGeometry()

        # Calculate center point
        center_point = screen.center()

        # Move window to center
        window_geometry.moveCenter(center_point)
        self.move(window_geometry.topLeft())

if __name__ == '__main__':
    app = QApplication(sys.argv)

    # Set application style
    app.setStyle('Fusion')

    # Create window first to access settings manager
    window = MainWindow()

    # Load saved theme or default to dark
    settings = window.settings_manager.get_settings()
    theme = settings.get('app_theme', 'dark')
    window.apply_theme(theme)

    window.show()
    sys.exit(app.exec())