from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, 
                            QPushButton, QLabel, QSplitter, QFileDialog,
                            QCheckBox, QLineEdit, QToolBar, QStatusBar,
                            QMessageBox, QPlainTextEdit, QTreeWidget, QTreeWidgetItem,
                            QTableWidget, QTableWidgetItem, QHeaderView)
from PyQt6.QtCore import Qt, QRegularExpression, QSize
from PyQt6.QtGui import QTextCharFormat, QColor, QTextCursor, QSyntaxHighlighter, QPainter, QTextFormat, QFont
from .data_files_manager import DataFilesManager
from .data_files_templates import DataFilesTemplates
import os
import xml.etree.ElementTree as ET
import json
import csv

class TextHighlighter(QSyntaxHighlighter):
    """Syntax highlighter for text search."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.search_format = QTextCharFormat()
        self.search_format.setBackground(QColor("#FFD700"))  # Gold background
        self.search_pattern = ""
        
    def set_search_pattern(self, pattern):
        """Set the search pattern and rehighlight."""
        self.search_pattern = pattern
        self.rehighlight()
        
    def highlightBlock(self, text):
        """Highlight matching text in the block."""
        if not self.search_pattern:
            return
            
        index = 0
        while True:
            index = text.find(self.search_pattern, index)
            if index == -1:
                break
            self.setFormat(index, len(self.search_pattern), self.search_format)
            index += 1

class LineNumberArea(QWidget):
    """Widget for displaying line numbers."""
    def __init__(self, editor):
        super().__init__(editor)
        self.editor = editor

    def sizeHint(self):
        return QSize(self.editor.line_number_area_width(), 0)

    def paintEvent(self, event):
        self.editor.line_number_area_paint_event(event)

class PreviewTextEdit(QPlainTextEdit):
    """Custom text edit with line number support."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.line_number_area = LineNumberArea(self)
        self.blockCountChanged.connect(self.update_line_number_area_width)
        self.updateRequest.connect(self.update_line_number_area)
        # Always show line numbers
        self.update_line_number_area_width(0)

    def line_number_area_width(self):
        digits = 1
        max_value = max(1, self.blockCount())
        while max_value >= 10:
            max_value //= 10
            digits += 1
        space = 3 + self.fontMetrics().horizontalAdvance('9') * digits
        return space

    def update_line_number_area_width(self, _):
        # Always set the margin for line numbers
        self.setViewportMargins(self.line_number_area_width(), 0, 0, 0)

    def update_line_number_area(self, rect, dy):
        if dy:
            self.line_number_area.scroll(0, dy)
        else:
            self.line_number_area.update(0, rect.y(), self.line_number_area.width(), rect.height())
        if rect.contains(self.viewport().rect()):
            self.update_line_number_area_width(0)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        cr = self.contentsRect()
        self.line_number_area.setGeometry(cr.left(), cr.top(), self.line_number_area_width(), cr.height())

    def line_number_area_paint_event(self, event):
        painter = QPainter(self.line_number_area)
        painter.fillRect(event.rect(), QColor("#000044"))

        block = self.firstVisibleBlock()
        block_number = block.blockNumber()
        top = round(self.blockBoundingGeometry(block).translated(self.contentOffset()).top())
        bottom = top + round(self.blockBoundingRect(block).height())

        while block.isValid() and top <= event.rect().bottom():
            if block.isVisible() and bottom >= event.rect().top():
                number = str(block_number + 1)
                painter.setPen(QColor("#FFFF00"))
                painter.drawText(0, top, self.line_number_area.width() - 5, self.fontMetrics().height(),
                               Qt.AlignmentFlag.AlignRight, number)

            block = block.next()
            top = bottom
            bottom = top + round(self.blockBoundingRect(block).height())
            block_number += 1

class XMLTreeWidget(QTreeWidget):
    """Custom tree widget for displaying XML structure."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setHeaderLabels(["Element", "Attributes"])
        self.setStyleSheet("""
            QTreeWidget {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
                font-size: 14px;
            }
            QTreeWidget::item {
                padding: 2px;
            }
            QTreeWidget::item:selected {
                background-color: #000088;
            }
        """)
        self.setColumnWidth(0, 200)  # Set initial width for element column
        
    def load_xml(self, xml_content):
        """Load XML content into the tree view."""
        self.clear()
        try:
            root = ET.fromstring(xml_content)
            self._add_element_to_tree(root)
            self.expandToDepth(0)  # Expand first level by default
        except ET.ParseError as e:
            QMessageBox.critical(self, "XML Error", f"Failed to parse XML: {str(e)}")
            
    def _add_element_to_tree(self, element, parent=None):
        """Recursively add XML elements to the tree."""
        # Create item text with element tag
        item_text = element.tag
        if element.text and element.text.strip():
            item_text += f" = {element.text.strip()}"
            
        # Create tree item
        if parent is None:
            item = QTreeWidgetItem(self, [item_text])
        else:
            item = QTreeWidgetItem(parent, [item_text])
            
        # Add attributes
        if element.attrib:
            attrs = []
            for key, value in element.attrib.items():
                attrs.append(f"{key}='{value}'")
            item.setText(1, " ".join(attrs))
            
        # Add child elements
        for child in element:
            self._add_element_to_tree(child, item)

class JSONTreeWidget(QTreeWidget):
    """Custom tree widget for displaying JSON structure."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setHeaderLabels(["Key", "Value"])
        self.setStyleSheet("""
            QTreeWidget {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
                font-size: 14px;
            }
            QTreeWidget::item {
                padding: 2px;
            }
            QTreeWidget::item:selected {
                background-color: #000088;
            }
        """)
        self.setColumnWidth(0, 200)  # Set initial width for key column
        
    def load_json(self, json_content):
        """Load JSON content into the tree view."""
        self.clear()
        try:
            data = json.loads(json_content)
            self._add_value_to_tree(data)
            self.expandToDepth(0)  # Expand first level by default
        except json.JSONDecodeError as e:
            QMessageBox.critical(self, "JSON Error", f"Failed to parse JSON: {str(e)}")
            
    def _add_value_to_tree(self, value, parent=None, key=None):
        """Recursively add JSON values to the tree."""
        if isinstance(value, dict):
            # Create item for dictionary
            if parent is None:
                item = QTreeWidgetItem(self, [key if key else "Object"])
            else:
                item = QTreeWidgetItem(parent, [key if key else "Object"])
            item.setText(1, "{}")
            
            # Add dictionary items
            for k, v in value.items():
                self._add_value_to_tree(v, item, k)
                
        elif isinstance(value, list):
            # Create item for array
            if parent is None:
                item = QTreeWidgetItem(self, [key if key else "Array"])
            else:
                item = QTreeWidgetItem(parent, [key if key else "Array"])
            item.setText(1, f"[{len(value)} items]")
            
            # Add array items
            for i, v in enumerate(value):
                self._add_value_to_tree(v, item, f"[{i}]")
                
        else:
            # Create item for primitive value
            if parent is None:
                item = QTreeWidgetItem(self, [key if key else "Value"])
            else:
                item = QTreeWidgetItem(parent, [key if key else "Value"])
                
            # Format value based on type
            if value is None:
                item.setText(1, "null")
            elif isinstance(value, bool):
                item.setText(1, str(value).lower())
            elif isinstance(value, (int, float)):
                item.setText(1, str(value))
            else:
                item.setText(1, f'"{str(value)}"')

class CSVTableWidget(QTableWidget):
    """Custom table widget for displaying CSV data."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("""
            QTableWidget {
                background-color: #000066;
                color: yellow;
                border: none;
                gridline-color: #000088;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QTableWidget::item:selected {
                background-color: #000088;
            }
            QHeaderView::section {
                background-color: #000044;
                color: yellow;
                padding: 5px;
                border: none;
                font-size: 14px;
            }
        """)
        self.setAlternatingRowColors(True)
        self.setShowGrid(True)
        self.setSortingEnabled(True)
        self.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        self.horizontalHeader().setStretchLastSection(True)
        self.verticalHeader().setVisible(False)
        
    def load_csv(self, csv_content):
        """Load CSV content into the table view."""
        self.clear()
        
        try:
            # First try to detect the delimiter
            first_line = csv_content.splitlines()[0]
            delimiters = [',', ';', '\t', '|', ':']  # Common CSV delimiters
            
            # Try each delimiter and count the number of columns
            delimiter_counts = {}
            for delimiter in delimiters:
                count = len(first_line.split(delimiter))
                if count > 1:  # Only consider delimiters that actually split the line
                    delimiter_counts[delimiter] = count
            
            # If no delimiters worked, default to comma
            if not delimiter_counts:
                delimiter = ','
            else:
                # Use the delimiter that produced the most columns
                delimiter = max(delimiter_counts.items(), key=lambda x: x[1])[0]
            
            # Parse CSV content with the detected delimiter
            csv_reader = csv.reader(csv_content.splitlines(), delimiter=delimiter)
            rows = list(csv_reader)  # Convert to list to get all rows
            
            if not rows:
                QMessageBox.warning(self, "CSV Warning", "No valid data found in the CSV file.")
                return
                
            # Get dimensions
            num_rows = len(rows)
            num_cols = max(len(row) for row in rows)
            
            # Set up table
            self.setRowCount(num_rows)
            self.setColumnCount(num_cols)
            
            # Set headers from first row
            headers = rows[0]
            # Pad headers if needed
            while len(headers) < num_cols:
                headers.append(f"Column {len(headers) + 1}")
            self.setHorizontalHeaderLabels(headers)
            
            # Add data
            for row_idx, row in enumerate(rows):
                # Pad row if needed
                while len(row) < num_cols:
                    row.append("")
                for col_idx, value in enumerate(row):
                    item = QTableWidgetItem(value)
                    item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)  # Make read-only
                    self.setItem(row_idx, col_idx, item)
                    
            # Resize columns to content
            self.resizeColumnsToContents()
            
            # Update delimiter label in parent dialog if it exists
            parent_dialog = self.parent()
            while parent_dialog and not isinstance(parent_dialog, DataFilesDialog):
                parent_dialog = parent_dialog.parent()
            
            if parent_dialog and hasattr(parent_dialog, 'delimiter_label'):
                if delimiter != ',':
                    parent_dialog.delimiter_label.setText(f"Delimiter: '{delimiter}'")
                    parent_dialog.delimiter_label.setVisible(True)
                else:
                    parent_dialog.delimiter_label.setVisible(False)
            
        except Exception as e:
            QMessageBox.critical(self, "CSV Error", f"Failed to parse CSV: {str(e)}")

class DataFilesDialog(QWidget):
    """Dialog for handling data files."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.data_manager = DataFilesManager()
        self.settings_manager = parent.settings_manager if parent else None
        self.setup_ui()
        self.connect_signals()
        
        # Apply settings from settings_manager if available
        if self.settings_manager:
            # Apply settings to preview text
            self.settings_manager.apply_data_files_settings(self.preview_text)
            
            # Apply font settings to structured data views as well (but not colors)
            settings = self.settings_manager.get_data_files_settings()
            font = QFont(settings["font_family"], settings["font_size"])
            
            # Apply font to tree and table views
            self.xml_tree.setFont(font)
            self.json_tree.setFont(font)
            self.csv_table.setFont(font)
        
    def setup_ui(self):
        """Set up the user interface."""
        # Main layout
        layout = QVBoxLayout(self)
        
        # Data file controls
        controls_layout = QHBoxLayout()
        self.new_button = QPushButton("New File")
        self.open_button = QPushButton("Open File")
        self.save_button = QPushButton("Save File")
        self.save_as_button = QPushButton("Save As...")
        self.insert_code_button = QPushButton("Insert Data Code")
        controls_layout.addWidget(self.new_button)
        controls_layout.addWidget(self.open_button)
        controls_layout.addWidget(self.save_button)
        controls_layout.addWidget(self.save_as_button)
        controls_layout.addWidget(self.insert_code_button)
        layout.addLayout(controls_layout)
        
        # Create splitter for preview and info
        splitter = QSplitter(Qt.Orientation.Vertical)
        
        # Info section
        info_widget = QWidget()
        info_layout = QVBoxLayout(info_widget)
        info_layout.setContentsMargins(0, 0, 0, 0)
        
        # Create horizontal layout for labels
        labels_layout = QHBoxLayout()
        
        # Add info label
        self.info_label = QLabel("File Information:")
        self.info_label.setStyleSheet("color: yellow; font-size: 14px;")
        labels_layout.addWidget(self.info_label)
        
        # Add validation status label
        self.validation_label = QLabel()
        self.validation_label.setStyleSheet("color: yellow; font-size: 14px;")
        self.validation_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        labels_layout.addWidget(self.validation_label)
        
        info_layout.addLayout(labels_layout)
        
        self.info_text = QTextEdit()
        self.info_text.setReadOnly(True)
        self.info_text.setStyleSheet("""
            QTextEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 10px;
                font-size: 16px;
                font-family: 'MesloLGS NF', monospace;
                line-height: 150%;
            }
        """)
        info_layout.addWidget(self.info_text)
        
        # Preview section
        preview_widget = QWidget()
        preview_layout = QVBoxLayout(preview_widget)
        preview_layout.setContentsMargins(0, 0, 0, 0)
        
        # Preview toolbar
        preview_toolbar = QToolBar()
        preview_toolbar.setStyleSheet("""
            QToolBar {
                background-color: #000066;
                border: none;
                spacing: 5px;
            }
            QToolButton {
                background-color: #000066;
                color: yellow;
                border: 1px solid #666;
                padding: 3px;
            }
            QToolButton:hover {
                background-color: #000088;
            }
        """)
        
        # Word wrap checkbox
        self.word_wrap_check = QCheckBox("Word Wrap")
        self.word_wrap_check.setStyleSheet("color: yellow;")
        preview_toolbar.addWidget(self.word_wrap_check)
        
        # Search box
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search...")
        self.search_box.setStyleSheet("""
            QLineEdit {
                background-color: #000066;
                color: yellow;
                border: 1px solid #666;
                padding: 3px;
            }
        """)
        preview_toolbar.addWidget(self.search_box)
        
        # Add view mode toggle button
        self.view_mode_button = QPushButton("Switch to Edit Mode")
        self.view_mode_button.setStyleSheet("""
            QPushButton {
                background-color: #000066;
                color: yellow;
                border: 1px solid #666;
                padding: 3px;
            }
            QPushButton:hover {
                background-color: #000088;
            }
        """)
        preview_toolbar.addWidget(self.view_mode_button)
        
        preview_layout.addWidget(preview_toolbar)
        
        # Create horizontal layout for preview labels
        preview_labels_layout = QHBoxLayout()
        
        # Add preview label
        self.preview_label = QLabel("Data Preview:")
        self.preview_label.setStyleSheet("color: yellow;")
        preview_labels_layout.addWidget(self.preview_label)
        
        # Add delimiter label
        self.delimiter_label = QLabel()
        self.delimiter_label.setStyleSheet("color: yellow;")
        self.delimiter_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        preview_labels_layout.addWidget(self.delimiter_label)
        
        preview_layout.addLayout(preview_labels_layout)
        
        # Create preview widgets
        self.preview_text = PreviewTextEdit()
        self.preview_text.setReadOnly(False)
        self.preview_text.setStyleSheet("""
            QPlainTextEdit {
                background-color: #000066;
                color: yellow;
                border: none;
                padding: 5px;
            }
        """)
        
        self.xml_tree = XMLTreeWidget()
        self.xml_tree.setVisible(False)
        
        self.json_tree = JSONTreeWidget()
        self.json_tree.setVisible(False)
        
        self.csv_table = CSVTableWidget()
        self.csv_table.setVisible(False)
        
        # Add all preview widgets to layout
        preview_layout.addWidget(self.preview_text)
        preview_layout.addWidget(self.xml_tree)
        preview_layout.addWidget(self.json_tree)
        preview_layout.addWidget(self.csv_table)
        
        # Status bar
        self.status_bar = QStatusBar()
        self.status_bar.setStyleSheet("""
            QStatusBar {
                background-color: #000066;
                color: yellow;
            }
        """)
        preview_layout.addWidget(self.status_bar)
        
        # Add widgets to splitter
        splitter.addWidget(info_widget)
        splitter.addWidget(preview_widget)
        
        # Set initial splitter sizes with more space for preview
        splitter.setSizes([200, 400])
        
        # Add splitter to main layout
        layout.addWidget(splitter)
        
        # Create text highlighter
        self.text_highlighter = TextHighlighter(self.preview_text.document())
        
        # Initialize view mode
        self.is_edit_mode = False
        
    def connect_signals(self):
        """Connect signals and slots."""
        self.new_button.clicked.connect(self.new_file)
        self.open_button.clicked.connect(self.open_file)
        self.save_button.clicked.connect(self.save_file)
        self.save_as_button.clicked.connect(self.save_file_as)
        self.insert_code_button.clicked.connect(self.insert_data_code)
        self.view_mode_button.clicked.connect(self.toggle_view_mode)
        
        # Connect data manager signals
        self.data_manager.file_opened.connect(self.on_file_opened)
        self.data_manager.file_saved.connect(self.on_file_saved)
        self.data_manager.error_occurred.connect(self.on_error)
        
        # Connect preview options
        self.word_wrap_check.stateChanged.connect(self.toggle_word_wrap)
        self.search_box.textChanged.connect(self.update_search)
        self.preview_text.cursorPositionChanged.connect(self.update_status_bar)
        
    def toggle_view_mode(self):
        """Toggle between preview and edit modes."""
        if not self.data_manager.current_file:
            return
            
        file_ext = os.path.splitext(self.data_manager.current_file)[1].lower()
        
        if self.is_edit_mode:
            # Switch to preview mode
            self.is_edit_mode = False
            self.view_mode_button.setText("Switch to Edit Mode")
            
            # Get content from text editor
            content = self.preview_text.toPlainText()
            
            # Apply data_files settings for preview mode (font and colors)
            if self.settings_manager:
                self.settings_manager.apply_data_files_settings(self.preview_text)
            
            # Update preview based on file type
            if file_ext == '.xml':
                self.xml_tree.setVisible(True)
                self.preview_text.setVisible(False)
                self.xml_tree.load_xml(content)
            elif file_ext == '.json':
                self.json_tree.setVisible(True)
                self.preview_text.setVisible(False)
                self.json_tree.load_json(content)
            elif file_ext == '.csv':
                self.csv_table.setVisible(True)
                self.preview_text.setVisible(False)
                self.csv_table.load_csv(content)
            else:
                self.preview_text.setReadOnly(True)
                
        else:
            # Switch to edit mode
            self.is_edit_mode = True
            self.view_mode_button.setText("Switch to Preview Mode")
            
            # Get content from current view
            if file_ext == '.xml':
                content = self._get_xml_text()
                self.xml_tree.setVisible(False)
            elif file_ext == '.json':
                content = self._get_json_text()
                self.json_tree.setVisible(False)
            elif file_ext == '.csv':
                content = self._get_csv_text()
                self.csv_table.setVisible(False)
            else:
                content = self.preview_text.toPlainText()
                
            # Show text editor
            self.preview_text.setVisible(True)
            self.preview_text.setReadOnly(False)
            self.preview_text.setPlainText(content)
            
            # Apply only font settings for edit mode (different colors)
            if self.settings_manager:
                # Get the font settings but use different colors for edit mode
                settings = self.settings_manager.get_data_files_settings()
                font = QFont(settings["font_family"], settings["font_size"])
                self.preview_text.setFont(font)
                
                # Set a different color scheme to make it obvious we're in edit mode
                self.preview_text.setStyleSheet(f"""
                    QPlainTextEdit {{
                        background-color: #333333;
                        color: #FFFFFF;
                        border: 2px solid #FF9900;
                        padding: 5px;
                        font-family: '{settings["font_family"]}';
                    }}
                """)
                
    def _get_xml_text(self):
        """Get XML content as text with proper formatting."""
        try:
            # Get the root element from the tree
            root = self.xml_tree.topLevelItem(0)
            if not root:
                return ""
                
            # Start building the XML string
            xml_str = []
            
            def add_element(item, level=0):
                # Get element text and attributes
                text = item.text(0)
                attrs = item.text(1)
                
                # Split text into tag and content
                if " = " in text:
                    tag, content = text.split(" = ", 1)
                else:
                    tag = text
                    content = None
                
                # Create opening tag with attributes
                indent = "    " * level
                if attrs:
                    xml_str.append(f"{indent}<{tag} {attrs}>")
                else:
                    xml_str.append(f"{indent}<{tag}>")
                
                # Add content if present
                if content:
                    xml_str.append(f"{indent}    {content}")
                
                # Add child elements
                for i in range(item.childCount()):
                    add_element(item.child(i), level + 1)
                
                # Add closing tag
                xml_str.append(f"{indent}</{tag}>")
            
            # Process the root element
            add_element(root)
            
            # Join with newlines and add XML declaration
            return '<?xml version="1.0" encoding="UTF-8"?>\n' + '\n'.join(xml_str)
            
        except Exception as e:
            QMessageBox.warning(self, "Warning", f"Error formatting XML: {str(e)}")
            return self.preview_text.toPlainText()
            
    def _get_json_text(self):
        """Get JSON content as text with proper formatting."""
        try:
            # Get the root item from the tree
            root = self.json_tree.topLevelItem(0)
            if not root:
                return "{}"
                
            def build_dict(item):
                """Recursively build a Python dictionary from the tree."""
                result = {}
                
                # Get key and value
                key = item.text(0)
                value = item.text(1)
                
                # Handle array indices
                if key.startswith("[") and key.endswith("]"):
                    key = None
                
                # Handle different value types
                if value == "{}":  # Object
                    for i in range(item.childCount()):
                        child = item.child(i)
                        child_key = child.text(0)
                        child_value = child.text(1)
                        
                        # Handle array indices
                        if child_key.startswith("[") and child_key.endswith("]"):
                            child_key = None
                            
                        # Handle nested structures
                        if child_value == "{}":  # Nested object
                            result[child_key] = build_dict(child)
                        elif child_value.startswith("[") and child_value.endswith("]"):  # Array
                            result[child_key] = [child.child(j).text(1).strip('"') for j in range(child.childCount())]
                        else:  # Primitive value
                            # Remove quotes from string values
                            if child_value.startswith('"') and child_value.endswith('"'):
                                child_value = child_value[1:-1]
                            result[child_key] = child_value
                            
                elif value.startswith("[") and value.endswith("]"):  # Array
                    return [item.child(i).text(1).strip('"') for i in range(item.childCount())]
                else:  # Primitive value
                    # Remove quotes from string values
                    if value.startswith('"') and value.endswith('"'):
                        value = value[1:-1]
                    return value
                    
                return result
            
            # Build the dictionary
            data = build_dict(root)
            
            # Convert to JSON with proper formatting
            json_text = json.dumps(data, indent=4)
            
            # Validate the JSON structure
            try:
                json.loads(json_text)
            except json.JSONDecodeError as e:
                raise
            
            return json_text
            
        except Exception as e:
            QMessageBox.warning(self, "Warning", f"Error formatting JSON: {str(e)}")
            return self.preview_text.toPlainText()
            
    def _get_csv_text(self):
        """Get CSV content as text with proper formatting."""
        try:
            # Get the delimiter from the label
            delimiter = ','
            if self.delimiter_label.isVisible():
                delimiter_text = self.delimiter_label.text()
                if "Delimiter: '" in delimiter_text:
                    delimiter = delimiter_text.split("'")[1]
            
            # Start building the CSV string
            csv_rows = []
            
            # Add headers
            headers = []
            for col in range(self.csv_table.columnCount()):
                header = self.csv_table.horizontalHeaderItem(col).text()
                headers.append(header)
            csv_rows.append(delimiter.join(headers))
            
            # Add data rows
            for row in range(self.csv_table.rowCount()):
                row_data = []
                for col in range(self.csv_table.columnCount()):
                    item = self.csv_table.item(row, col)
                    value = item.text() if item else ""
                    
                    # Handle special characters
                    if any(c in value for c in [delimiter, '"', '\n']):
                        value = f'"{value.replace(chr(34), chr(34)*2)}"'
                    
                    row_data.append(value)
                csv_rows.append(delimiter.join(row_data))
            
            # Join with newlines
            return '\n'.join(csv_rows)
            
        except Exception as e:
            QMessageBox.warning(self, "Warning", f"Error formatting CSV: {str(e)}")
            return self.preview_text.toPlainText()
        
    def save_file(self):
        """Save the current data file."""
        if not self.data_manager.current_file:
            # If no file is open, treat this as a "Save As" operation
            self.save_file_as()
            return
            
        # Get content based on current view and mode
        if self.is_edit_mode:
            content = self.preview_text.toPlainText()
        else:
            file_ext = os.path.splitext(self.data_manager.current_file)[1].lower()
            if file_ext == '.xml':
                content = self._get_xml_text()
            elif file_ext == '.json':
                content = self._get_json_text()
            elif file_ext == '.csv':
                content = self._get_csv_text()
            else:
                content = self.preview_text.toPlainText()
            
        try:
            # Save the file
            with open(self.data_manager.current_file, 'w') as f:
                f.write(content)
            self.status_bar.showMessage(f"File saved: {self.data_manager.current_file}", 3000)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save file: {str(e)}")
            
    def new_file(self):
        """Create a new file."""
        # Get file name from user
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "New File",
            os.path.join("data", "new_file.txt"),  # Default to data folder
            "All Files (*.*);;Text Files (*.txt);;CSV Files (*.csv);;JSON Files (*.json);;XML Files (*.xml)"
        )
        
        if not file_path:
            return
            
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            # Create empty file
            with open(file_path, 'w') as f:
                f.write("")
                
            # Update current file
            self.data_manager.current_file = file_path
            
            # Set to edit mode for new files
            self.is_edit_mode = True
            self.view_mode_button.setText("Switch to Preview Mode")
            
            # Show text editor
            self.preview_text.clear()
            self.preview_text.setVisible(True)
            self.preview_text.setReadOnly(False)
            self.xml_tree.setVisible(False)
            self.json_tree.setVisible(False)
            self.csv_table.setVisible(False)
            
            # Apply only font settings for edit mode (different colors)
            if self.settings_manager:
                # Get the font settings but use different colors for edit mode
                settings = self.settings_manager.get_data_files_settings()
                font = QFont(settings["font_family"], settings["font_size"])
                self.preview_text.setFont(font)
                
                # Set a different color scheme to make it obvious we're in edit mode
                self.preview_text.setStyleSheet(f"""
                    QPlainTextEdit {{
                        background-color: #333333;
                        color: #FFFFFF;
                        border: 2px solid #FF9900;
                        padding: 5px;
                        font-family: '{settings["font_family"]}';
                    }}
                """)
            
            # Update status
            self.status_bar.showMessage(f"New file created: {file_path}", 3000)
            
            # Update info display
            info = self.data_manager.get_file_info(file_path)
            if info:
                self._update_info_display(info)
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create file: {str(e)}")
            
    def on_file_opened(self, file_path, content):
        """Handle file opened signal."""
        # Update preview based on file type
        file_ext = os.path.splitext(file_path)[1].lower()
        
        # Hide all preview widgets first
        self.preview_text.setVisible(False)
        self.xml_tree.setVisible(False)
        self.json_tree.setVisible(False)
        self.csv_table.setVisible(False)
        
        # Set initial view mode
        self.is_edit_mode = False
        self.view_mode_button.setText("Switch to Edit Mode")
        
        # Apply data_files settings for preview mode (font and colors)
        if self.settings_manager:
            self.settings_manager.apply_data_files_settings(self.preview_text)
            
            # Apply font settings to structured data views as well (but not colors)
            settings = self.settings_manager.get_data_files_settings()
            font = QFont(settings["font_family"], settings["font_size"])
            
            # Apply font to tree and table views
            if hasattr(self, 'xml_tree'):
                self.xml_tree.setFont(font)
            if hasattr(self, 'json_tree'):
                self.json_tree.setFont(font)
            if hasattr(self, 'csv_table'):
                self.csv_table.setFont(font)
        
        if file_ext == '.xml':
            self.xml_tree.setVisible(True)
            self.xml_tree.load_xml(content)
            self.word_wrap_check.setVisible(False)
            self.search_box.setVisible(False)
        elif file_ext == '.json':
            self.json_tree.setVisible(True)
            self.json_tree.load_json(content)
            self.word_wrap_check.setVisible(False)
            self.search_box.setVisible(False)
        elif file_ext == '.csv':
            self.csv_table.setVisible(True)
            self.csv_table.load_csv(content)
            self.word_wrap_check.setVisible(False)
            self.search_box.setVisible(False)
        else:
            self.preview_text.setVisible(True)
            self.preview_text.setPlainText(content)
            self.preview_text.setReadOnly(True)
            self.word_wrap_check.setVisible(True)
            self.search_box.setVisible(True)
        
        # Update info
        info = self.data_manager.get_file_info(file_path)
        if info:
            self._update_info_display(info)
            
    def on_file_saved(self, file_path):
        """Handle file saved signal."""
        # Update info
        info = self.data_manager.get_file_info(file_path)
        if info:
            self._update_info_display(info)
            
    def on_error(self, error_message):
        """Handle error signal."""
        QMessageBox.critical(self, "Error", error_message)
        
    def _update_info_display(self, info):
        """Update the info display with file information."""
        # Update validation status label
        if info['validation_status']['is_valid']:
            self.validation_label.setText("✓ Valid")
            self.validation_label.setStyleSheet("color: #00FF00; font-size: 14px;")  # Green for valid
        else:
            self.validation_label.setText("✗ Invalid")
            self.validation_label.setStyleSheet("color: #FF6B6B; font-size: 14px;")  # Red for invalid
            
        # Update main info text
        text = f"File: {info['name']}\n"
        text += f"Type: {info['type']}\n"
        text += f"Size: {info['size_human']}\n"
        text += f"Created: {info['created']}\n"
        text += f"Modified: {info['modified']}\n\n"
        
        # Content statistics
        text += "Content Statistics:\n"
        text += f"Lines: {info['content_stats']['lines']}\n"
        text += f"Non-empty lines: {info['content_stats']['non_empty_lines']}\n"
        text += f"Words: {info['content_stats']['words']}\n"
        text += f"Characters: {info['content_stats']['characters']}\n\n"
        
        # Text-specific information
        if 'encoding' in info:
            text += "Text Information:\n"
            text += f"Encoding: {info['encoding']}\n"
            text += f"Line endings: {info['line_endings']}\n"
            if info['has_bom']:
                text += "Has UTF-8 BOM\n"
            text += f"Paragraphs: {info['text_stats']['paragraphs']}\n"
            text += f"Sentences: {info['text_stats']['sentences']}\n"
            text += f"Average line length: {info['text_stats']['avg_line_length']:.1f}\n"
            text += f"Maximum line length: {info['text_stats']['max_line_length']}\n\n"
            
        # Format-specific info
        if info['type'] == 'CSV':
            text += "CSV Information:\n"
            text += f"Columns: {info['columns']}\n"
            text += f"Has header: {info['has_header']}\n"
            if info['column_names']:
                text += f"Column names: {', '.join(info['column_names'])}\n"
        elif info['type'] == 'JSON':
            text += "JSON Information:\n"
            text += f"Type: {'Array' if info['is_array'] else 'Object'}\n"
            if info['is_array']:
                text += f"Array length: {info['array_length']}\n"
            if info['keys']:
                text += f"Keys: {', '.join(info['keys'])}\n"
        elif info['type'] == 'XML':
            text += "XML Information:\n"
            text += f"Root tag: {info['root_tag']}\n"
            text += f"Elements: {info['element_count']}\n"
            if info['attributes']:
                text += f"Attributes: {', '.join(info['attributes'])}\n"
            if info['namespaces']:
                text += f"Namespaces: {', '.join(info['namespaces'])}\n"
                
        self.info_text.setPlainText(text)
        
        # Show validation errors/warnings in a tooltip if any exist
        if not info['validation_status']['is_valid'] or info['validation_status']['warnings']:
            tooltip = []
            if not info['validation_status']['is_valid']:
                tooltip.extend(info['validation_status']['errors'])
            if info['validation_status']['warnings']:
                tooltip.extend(info['validation_status']['warnings'])
            self.validation_label.setToolTip('\n'.join(tooltip))
        else:
            self.validation_label.setToolTip('')
        
    def toggle_word_wrap(self, state):
        """Toggle word wrap in the preview."""
        if state == Qt.CheckState.Checked:
            self.preview_text.setLineWrapMode(QPlainTextEdit.LineWrapMode.WidgetWidth)
        else:
            self.preview_text.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
            
    def update_search(self, text):
        """Update search highlighting."""
        self.text_highlighter.set_search_pattern(text)
        
    def update_status_bar(self):
        """Update status bar with cursor position and selection info."""
        cursor = self.preview_text.textCursor()
        block = cursor.block()
        line = block.blockNumber() + 1
        col = cursor.columnNumber() + 1
        selected = len(cursor.selectedText())
        
        status = f"Line: {line}, Column: {col}"
        if selected:
            status += f", Selected: {selected} characters"
            
        self.status_bar.showMessage(status)
        
    def open_file(self):
        """Open a data file."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Data File",
            "",
            "Data Files (*.txt *.csv *.json *.xml);;All Files (*.*)"
        )
        
        if file_path:
            self.data_manager.open_file(file_path)
            
    def save_file_as(self):
        """Save the current file with a new name."""
        # Get file name from user
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save File",
            os.path.join("data", "new_file.txt"),  # Default to data folder
            "Text Files (*.txt);;All Files (*.*)"
        )
        
        if not file_path:
            return
            
        # Get content based on current view
        if self.preview_text.isVisible():
            content = self.preview_text.toPlainText()
        else:
            QMessageBox.warning(self, "Warning", "Only text files can be edited and saved.")
            return
            
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            # Save the file
            with open(file_path, 'w') as f:
                f.write(content)
                
            # Update current file
            self.data_manager.current_file = file_path
            
            # Update status
            self.status_bar.showMessage(f"File saved as: {file_path}", 3000)
            
            # Update info display
            info = self.data_manager.get_file_info(file_path)
            if info:
                self._update_info_display(info)
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save file: {str(e)}")
            
    def insert_data_code(self):
        """Insert code template for the current data file."""
        if not self.data_manager.current_file:
            QMessageBox.warning(self, "Warning", "No file is currently open.")
            return
            
        # Get file extension
        file_ext = os.path.splitext(self.data_manager.current_file)[1].lower()
        
        # Generate appropriate code template using DataFilesTemplates
        templates = DataFilesTemplates()
        
        if file_ext == '.csv':
            # Ask user which CSV template they want to use
            reply = QMessageBox.question(
                self,
                "CSV Template",
                "Choose CSV template type:\n\n"
                "Yes - Use pandas template (recommended for data analysis)\n"
                "No - Use simple CSV template (basic file reading)",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.Yes  # Default to pandas
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                # Use advanced pandas template for CSV files
                code = templates.get_advanced_csv_template(self.data_manager.current_file)
            else:
                # Use basic CSV template
                code = templates.get_csv_template(self.data_manager.current_file)
                
        elif file_ext == '.json':
            # Use advanced JSON template with validation
            code = templates.get_advanced_json_template(self.data_manager.current_file)
        elif file_ext == '.xml':
            # Use advanced XML template with XPath support
            code = templates.get_advanced_xml_template(self.data_manager.current_file)
        else:
            # Use basic text template for other files
            code = templates.get_text_template(self.data_manager.current_file)
            
        # Get the main window to insert the code
        main_window = self.window()
        if hasattr(main_window, 'code_editor'):
            # Insert the code at the current cursor position
            main_window.code_editor.insertPlainText(code)
            # Switch to the editor tab
            if hasattr(main_window, 'tab_widget'):
                main_window.tab_widget.setCurrentIndex(0)
        else:
            QMessageBox.warning(self, "Warning", "Could not find the code editor to insert the template.") 