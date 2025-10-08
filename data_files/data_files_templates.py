class DataFilesTemplates:
    """Provides code templates for handling different data file types."""
    
    @staticmethod
    def get_csv_template(file_path, has_header=True):
        """Get template for CSV file handling."""
        return f'''# Read CSV file
import csv

def read_csv_data(file_path="{file_path}", has_header={has_header}):
    """
    Read data from a CSV file.
    
    Args:
        file_path: Path to the CSV file
        has_header: Whether the file has a header row
        
    Returns:
        list: List of rows, where each row is a list of values
    """
    data = []
    with open(file_path, 'r', newline='') as csvfile:
        reader = csv.reader(csvfile)
        if has_header:
            header = next(reader, None)
        for row in reader:
            data.append(row)
    return data

# Example usage:
# data = read_csv_data()
# for row in data:
#     print(row)
'''

    @staticmethod
    def get_json_template(file_path):
        """Get template for JSON file handling."""
        return f'''# Read JSON file
import json

def read_json_data(file_path="{file_path}"):
    """
    Read data from a JSON file.
    
    Args:
        file_path: Path to the JSON file
        
    Returns:
        dict or list: The parsed JSON data
    """
    with open(file_path, 'r') as f:
        data = json.load(f)
    return data

# Example usage:
# data = read_json_data()
# print(data)
'''

    @staticmethod
    def get_xml_template(file_path):
        """Get template for XML file handling."""
        return f'''# Read XML file
import xml.etree.ElementTree as ET

def read_xml_data(file_path="{file_path}"):
    """
    Read data from an XML file.
    
    Args:
        file_path: Path to the XML file
        
    Returns:
        Element: The root element of the XML tree
    """
    tree = ET.parse(file_path)
    root = tree.getroot()
    return root

# Example usage:
# root = read_xml_data()
# for child in root:
#     print(child.tag, child.attrib)
'''

    @staticmethod
    def get_text_template(file_path):
        """Get template for text file handling."""
        return f'''# Read text file
def read_text_data(file_path="{file_path}"):
    """
    Read data from a text file.
    
    Args:
        file_path: Path to the text file
        
    Returns:
        str: The contents of the file
    """
    with open(file_path, 'r') as f:
        data = f.read()
    return data

# Example usage:
# text = read_text_data()
# print(text)
'''

    @staticmethod
    def get_advanced_csv_template(file_path, has_header=True):
        """Get advanced template for CSV file handling with pandas."""
        return f'''# Read CSV file with pandas
import pandas as pd

def read_csv_data(file_path="{file_path}", has_header={has_header}):
    """
    Read data from a CSV file using pandas.
    
    Args:
        file_path: Path to the CSV file
        has_header: Whether the file has a header row
        
    Returns:
        DataFrame: Pandas DataFrame containing the CSV data
    """
    # Read the CSV file
    df = pd.read_csv(file_path, header=0 if has_header else None)
    
    # Basic data cleaning
    df = df.dropna()  # Remove rows with missing values
    
    return df

# Example usage:
# df = read_csv_data()
# print(df.head())  # Show first 5 rows
# print(df.describe())  # Show statistical summary
'''

    @staticmethod
    def get_advanced_json_template(file_path):
        """Get advanced template for JSON file handling with validation."""
        return f'''# Read JSON file with validation
import json
from jsonschema import validate

# Define the expected schema
schema = {{
    "type": "object",
    "properties": {{
        # Add your expected properties here
        "example": {{"type": "string"}}
    }},
    "required": ["example"]
}}

def read_json_data(file_path="{file_path}"):
    """
    Read and validate data from a JSON file.
    
    Args:
        file_path: Path to the JSON file
        
    Returns:
        dict: The validated JSON data
        
    Raises:
        ValueError: If the JSON data doesn't match the schema
    """
    with open(file_path, 'r') as f:
        data = json.load(f)
        
    # Validate against schema
    try:
        validate(instance=data, schema=schema)
    except Exception as e:
        raise ValueError(f"Invalid JSON data: {{str(e)}}")
        
    return data

# Example usage:
# data = read_json_data()
# print(data)
'''

    @staticmethod
    def get_advanced_xml_template(file_path):
        """Get advanced template for XML file handling with XPath."""
        return f'''# Read XML file with XPath support
import xml.etree.ElementTree as ET
from xml.etree.ElementTree import Element

def read_xml_data(file_path="{file_path}"):
    """
    Read data from an XML file with XPath support.
    
    Args:
        file_path: Path to the XML file
        
    Returns:
        Element: The root element of the XML tree
    """
    tree = ET.parse(file_path)
    root = tree.getroot()
    return root

def find_elements(root: Element, xpath: str):
    """
    Find elements in the XML tree using XPath.
    
    Args:
        root: The root element of the XML tree
        xpath: XPath expression to find elements
        
    Returns:
        list: List of matching elements
    """
    return root.findall(xpath)

# Example usage:
# root = read_xml_data()
# elements = find_elements(root, ".//item")  # Find all 'item' elements
# for element in elements:
#     print(element.tag, element.attrib)
''' 