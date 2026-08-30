import os
import json
import csv
import xml.etree.ElementTree as ET
from datetime import datetime
from PyQt6.QtCore import QObject, pyqtSignal

class DataFilesManager(QObject):
    """Manages data file operations and validation."""
    
    # Signals
    file_opened = pyqtSignal(str, str)  # file_path, content
    file_saved = pyqtSignal(str)  # file_path
    error_occurred = pyqtSignal(str)  # error_message
    
    def __init__(self):
        super().__init__()
        self.current_file = None
        self.current_content = None
        
    def open_file(self, file_path):
        """Open and validate a data file."""
        try:
            # Check if file exists
            if not os.path.isfile(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")
                
            # Get file extension
            file_ext = os.path.splitext(file_path)[1].lower()
            
            # Read file content based on type
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Validate content based on file type
            if file_ext == '.csv':
                self._validate_csv(content)
            elif file_ext == '.json':
                self._validate_json(content)
            elif file_ext == '.xml':
                self._validate_xml(content)
                
            # Store current file info
            self.current_file = file_path
            self.current_content = content
            
            # Emit signal
            self.file_opened.emit(file_path, content)
            return True
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return False
            
    def save_file(self, file_path, content):
        """Save content to a data file."""
        try:
            # Get file extension
            file_ext = os.path.splitext(file_path)[1].lower()
            
            # Validate content before saving
            if file_ext == '.csv':
                self._validate_csv(content)
            elif file_ext == '.json':
                self._validate_json(content)
            elif file_ext == '.xml':
                self._validate_xml(content)
                
            # Save the file
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
                
            # Update current file info
            self.current_file = file_path
            self.current_content = content
            
            # Emit signal
            self.file_saved.emit(file_path)
            return True
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return False
            
    def get_file_info(self, file_path):
        """Get detailed information about a file."""
        try:
            stats = os.stat(file_path)
            file_ext = os.path.splitext(file_path)[1].lower()
            
            info = {
                'name': os.path.basename(file_path),
                'path': file_path,
                'size': stats.st_size,
                'size_human': self._format_size(stats.st_size),
                'modified': datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
                'created': datetime.fromtimestamp(stats.st_ctime).strftime('%Y-%m-%d %H:%M:%S'),
                'type': file_ext[1:].upper() if file_ext else 'Unknown',
                'content_stats': self._get_content_stats(file_path),
                'validation_status': self._get_validation_status(file_path)
            }
            
            # Add format-specific info
            if file_ext == '.csv':
                info.update(self._get_csv_info(file_path))
            elif file_ext == '.json':
                info.update(self._get_json_info(file_path))
            elif file_ext == '.xml':
                info.update(self._get_xml_info(file_path))
            else:
                # For text files or unknown types, add text analysis
                info.update(self._get_text_info(file_path))
                
            return info
            
        except Exception as e:
            self.error_occurred.emit(str(e))
            return None
            
    def _validate_csv(self, content):
        """Validate CSV content with detailed checks."""
        # Debug information (initialized before any check that could raise,
        # since the except handler below references it)
        debug_info = []
        try:
            # Split content into lines and filter out empty lines
            lines = [line for line in content.splitlines() if line.strip()]
            if not lines:
                raise ValueError("CSV file is empty")

            debug_info.append("=== CSV Debug Information ===")
            debug_info.append(f"Total lines in file: {len(content.splitlines())}")
            
            debug_info.append("\nFirst 5 lines:")
            for i, line in enumerate(content.splitlines()[:5]):
                debug_info.append(f"Line {i+1}: {repr(line)}")
            
            debug_info.append("\nLast 5 lines:")
            for i, line in enumerate(content.splitlines()[-5:]):
                debug_info.append(f"Line {len(content.splitlines())-4+i}: {repr(line)}")
            
            # Check for consistent number of columns
            reader = csv.reader(lines)
            first_row = next(reader)
            num_columns = len(first_row)
            
            debug_info.append(f"\nFirst row has {num_columns} columns: {first_row}")
            
            for i, row in enumerate(reader, 2):  # Start from line 2
                if len(row) != num_columns:
                    debug_info.append(f"\nError at line {i}:")
                    debug_info.append(f"Expected {num_columns} columns, got {len(row)}")
                    debug_info.append(f"Row content: {row}")
                    raise ValueError(f"Inconsistent number of columns at line {i}. Expected {num_columns}, got {len(row)}\n\nDebug Information:\n" + "\n".join(debug_info))
                    
            # Check for common CSV issues
            for i, line in enumerate(content.splitlines(), 1):
                if line.strip() and not line.strip().endswith(','):
                    # Check for unescaped quotes
                    if line.count('"') % 2 != 0:
                        debug_info.append(f"\nError at line {i}:")
                        debug_info.append(f"Unmatched quotes in line: {repr(line)}")
                        raise ValueError(f"Unmatched quotes at line {i}\n\nDebug Information:\n" + "\n".join(debug_info))
                        
        except Exception as e:
            if "Debug Information:" not in str(e):
                raise ValueError(f"Invalid CSV format: {str(e)}\n\nDebug Information:\n" + "\n".join(debug_info))
            raise
            
    def _validate_json(self, content):
        """Validate JSON content with detailed checks."""
        try:
            # Try to parse JSON
            data = json.loads(content)

            # Check for empty JSON (only an empty object/array counts as
            # "empty" - legitimate falsy values like 0, false, "" are valid JSON)
            if isinstance(data, (dict, list)) and not data:
                raise ValueError("JSON is empty")
                
            # Check for common JSON issues
            if isinstance(data, dict):
                # Check for duplicate keys
                keys = list(data.keys())
                if len(keys) != len(set(keys)):
                    raise ValueError("JSON contains duplicate keys")
                    
            # Check for maximum nesting depth
            def check_depth(obj, current_depth=0, max_depth=100):
                if current_depth > max_depth:
                    raise ValueError(f"JSON exceeds maximum nesting depth of {max_depth}")
                if isinstance(obj, dict):
                    for value in obj.values():
                        check_depth(value, current_depth + 1, max_depth)
                elif isinstance(obj, list):
                    for item in obj:
                        check_depth(item, current_depth + 1, max_depth)
                        
            check_depth(data)
            
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON format: {str(e)}")
            
    def _validate_xml(self, content):
        """Validate XML content with detailed checks."""
        try:
            # Try to parse XML
            root = ET.fromstring(content)
            
            # Check for empty XML
            if not root:
                raise ValueError("XML is empty")
                
            # Check for common XML issues
            def check_xml_structure(element, path=""):
                # Check for empty elements
                if not element.text and not element.attrib and not list(element):
                    raise ValueError(f"Empty element found at {path}")
                    
                # Check for invalid characters in text
                if element.text and any(ord(c) < 32 and c not in '\n\r\t' for c in element.text):
                    raise ValueError(f"Invalid characters in text at {path}")
                    
                # Recursively check children
                for child in element:
                    check_xml_structure(child, f"{path}/{child.tag}")
                    
            check_xml_structure(root, root.tag)
            
        except ET.ParseError as e:
            raise ValueError(f"Invalid XML format: {str(e)}")
            
    def _format_size(self, size):
        """Format file size in human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
        
    def _get_content_stats(self, file_path):
        """Get basic content statistics."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                lines = content.splitlines()
                return {
                    'lines': len(lines),
                    'non_empty_lines': len([l for l in lines if l.strip()]),
                    'words': len(content.split()),
                    'characters': len(content)
                }
        except Exception:
            return {'lines': 0, 'non_empty_lines': 0, 'words': 0, 'characters': 0}
            
    def _get_csv_info(self, file_path):
        """Get CSV-specific information."""
        try:
            with open(file_path, 'r', newline='') as f:
                reader = csv.reader(f)
                header = next(reader, None)
                return {
                    'columns': len(header) if header else 0,
                    'column_names': header if header else [],
                    'has_header': bool(header)
                }
        except Exception:
            return {'columns': 0, 'column_names': [], 'has_header': False}
            
    def _get_json_info(self, file_path):
        """Get JSON-specific information."""
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
                return {
                    'is_array': isinstance(data, list),
                    'is_object': isinstance(data, dict),
                    'keys': list(data.keys()) if isinstance(data, dict) else [],
                    'array_length': len(data) if isinstance(data, list) else 0
                }
        except Exception:
            return {'is_array': False, 'is_object': False, 'keys': [], 'array_length': 0}
            
    def _get_xml_info(self, file_path):
        """Get XML-specific information."""
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()
            return {
                'root_tag': root.tag,
                'element_count': len(root),
                'attributes': list(root.attrib.keys()),
                # Namespace introspection isn't available with the stdlib
                # ElementTree parser (that's an lxml-only feature).
                'namespaces': []
            }
        except Exception:
            return {'root_tag': '', 'element_count': 0, 'attributes': [], 'namespaces': []}
            
    def _get_validation_status(self, file_path):
        """Get validation status for the file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            file_ext = os.path.splitext(file_path)[1].lower()
            validation_result = {
                'is_valid': True,
                'errors': [],
                'warnings': []
            }
            
            # Perform format-specific validation
            if file_ext == '.csv':
                try:
                    self._validate_csv(content)
                except ValueError as e:
                    validation_result['is_valid'] = False
                    validation_result['errors'].append(str(e))
            elif file_ext == '.json':
                try:
                    self._validate_json(content)
                except ValueError as e:
                    validation_result['is_valid'] = False
                    validation_result['errors'].append(str(e))
            elif file_ext == '.xml':
                try:
                    self._validate_xml(content)
                except ValueError as e:
                    validation_result['is_valid'] = False
                    validation_result['errors'].append(str(e))
                    
            return validation_result
            
        except Exception as e:
            return {
                'is_valid': False,
                'errors': [str(e)],
                'warnings': []
            }
            
    def _get_text_info(self, file_path):
        """Get text-specific information about a file."""
        try:
            with open(file_path, 'rb') as f:
                content = f.read()
                
            # Detect encoding
            encodings = ['utf-8', 'ascii', 'latin1', 'cp1252']
            encoding = 'unknown'
            has_bom = False
            
            for enc in encodings:
                try:
                    text = content.decode(enc)
                    encoding = enc
                    if enc == 'utf-8' and content.startswith(b'\xef\xbb\xbf'):
                        has_bom = True
                    break
                except UnicodeDecodeError:
                    continue
                    
            # Detect line endings
            if b'\r\n' in content:
                line_endings = 'Windows (CRLF)'
            elif b'\r' in content:
                line_endings = 'Mac (CR)'
            else:
                line_endings = 'Unix (LF)'
                
            # Basic text statistics
            text = content.decode(encoding) if encoding != 'unknown' else ''
            paragraphs = len([p for p in text.split('\n\n') if p.strip()])
            sentences = len([s for s in text.replace('!', '.').replace('?', '.').split('.') if s.strip()])
            lines = text.split('\n')
            avg_line_length = sum(len(line) for line in lines) / len(lines) if lines else 0
            max_line_length = max(len(line) for line in lines) if lines else 0
            
            return {
                'encoding': encoding,
                'line_endings': line_endings,
                'has_bom': has_bom,
                'text_stats': {
                    'paragraphs': paragraphs,
                    'sentences': sentences,
                    'avg_line_length': avg_line_length,
                    'max_line_length': max_line_length
                }
            }
        except Exception:
            return {
                'encoding': 'unknown',
                'line_endings': 'unknown',
                'has_bom': False,
                'text_stats': {
                    'paragraphs': 0,
                    'sentences': 0,
                    'avg_line_length': 0,
                    'max_line_length': 0
                }
            } 