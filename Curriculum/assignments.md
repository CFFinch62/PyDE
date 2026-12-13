# PyDE Assignments and Projects

This document outlines the assignments and projects for the PyDE curriculum module, providing detailed requirements, objectives, and assessment criteria for each.

## Module 1 Assignment: Python Utility Library

**Objective:** Create a text and file processing utility library that demonstrates understanding of Python fundamentals, modern features, and effective use of the standard library.

**Requirements:**
1. Develop a utility library that:
   - Processes multiple file formats (text, CSV, JSON, YAML)
   - Implements at least 5 text processing functions:
     - Text statistics (word count, character frequency, etc.)
     - Text transformation (case conversion, formatting, etc.)
     - Pattern matching and extraction
     - Text cleaning and normalization
     - Custom text analysis algorithms
   - Provides file handling utilities:
     - Safe file reading/writing with proper error handling
     - Format conversion between different file types
     - Batch processing capabilities
   - Uses modern Python features:
     - Type annotations
     - F-strings
     - Context managers
     - Comprehensions
     - Proper exception handling

**Expected Python Elements:**
- Proper function definitions with docstrings
- Type annotations and hints
- Context managers for resource handling
- Exception handling patterns
- List/dict comprehensions
- Modern string formatting
- Standard library usage

**Submission Requirements:**
- Complete Python module(s) with proper organization
- Unit tests for key functions
- Documentation with examples
- Sample data files for testing

**Grading Rubric:**
- Functionality (40%): Library works as specified with all required features
- Code Quality (30%): Well-structured, pythonic code following PEP 8
- Modern Python (20%): Effective use of Python 3's modern features
- Documentation (10%): Clear docstrings and examples

## Module 2 Assignment: Object-Oriented Simulation Framework

**Objective:** Design and implement an object-oriented simulation framework that demonstrates understanding of Python's OOP capabilities, design patterns, and advanced class features.

**Requirements:**
1. Create a simulation framework for modeling a dynamic system:
   - Design a flexible, extensible class hierarchy
   - Implement at least 3 design patterns appropriate for the domain
   - Use proper encapsulation and information hiding
   - Apply inheritance, composition, and aggregation appropriately
   - Utilize Python's advanced OOP features:
     - Abstract base classes
     - Property decorators
     - Special methods (dunder methods)
     - Method overriding and polymorphism
   - Create a demo application showcasing the framework

**Expected Python Elements:**
- Class definitions with proper docstrings
- Inheritance hierarchies
- Abstract base classes (abc module)
- Property decorators
- Special methods (__str__, __repr__, etc.)
- Class and static methods
- Design pattern implementations
- Type hints for classes

**Submission Requirements:**
- Complete Python package with organized modules
- UML class diagram showing relationships
- Design document explaining OOP decisions
- Demo application showing framework usage

**Grading Rubric:**
- OOP Design (40%): Well-structured class hierarchy with appropriate patterns
- Implementation (30%): Correct implementation of Python OOP features
- Framework Flexibility (20%): Extensibility and reusability
- Demo Quality (10%): Effective showcase of framework capabilities

## Module 3 Assignment: Data Analytics Application

**Objective:** Create a data analytics application that demonstrates proficiency with Python's data processing libraries, functional programming techniques, and visualization capabilities.

**Requirements:**
1. Develop a data analytics application that:
   - Processes real-world datasets (provided or student-selected)
   - Implements data cleaning and preparation steps
   - Applies data transformation and analysis using:
     - NumPy for numerical operations
     - Pandas for data manipulation
     - At least one visualization library
   - Features both functional and object-oriented approaches:
     - Functional transformations (map, filter, etc.)
     - OOP for application structure
   - Generates meaningful insights and visualizations
   - Handles large datasets efficiently

**Expected Python Elements:**
- NumPy array operations
- Pandas DataFrame manipulation
- Visualization library usage (matplotlib, seaborn, etc.)
- Functional programming techniques
- Data pipelines
- Efficient iteration patterns
- Error handling for data operations

**Submission Requirements:**
- Complete Python application
- Sample datasets or data sources
- Documentation of analysis methodology
- Generated visualizations and insights

**Grading Rubric:**
- Data Processing (35%): Effective data cleaning and transformation
- Analysis Quality (25%): Meaningful insights and visualizations
- Implementation (25%): Proper use of libraries and techniques
- Performance (15%): Efficient handling of data

## Module 4 Final Project: Professional Python Application

**Objective:** Create a comprehensive Python application that demonstrates mastery of Python development practices, including testing, documentation, project organization, and deployment.

**Project Options (choose one):**

### Option 1: Web Application

Create a web application using Flask or FastAPI that:
- Implements a RESTful API
- Connects to a database
- Features proper authentication and authorization
- Provides a browser-based interface
- Follows modern web development practices

### Option 2: Data Science Pipeline

Create a complete data science pipeline that:
- Collects data from multiple sources
- Implements ETL processes
- Applies machine learning or statistical models
- Generates automated reports and visualizations
- Features parameter tuning and model evaluation

### Option 3: Automation System

Create an automation system that:
- Monitors resources or processes
- Implements event-driven actions
- Features scheduling capabilities
- Provides reporting and logging
- Includes a configuration system

### Option 4: Desktop Application

Create a desktop application using PyQt or Tkinter that:
- Implements a modern user interface
- Features data persistence
- Provides useful functionality to end-users
- Includes proper error handling and user feedback
- Follows desktop application best practices

### Option 5: Custom Project

Propose a custom project that:
- Solves a real-world problem
- Utilizes Python's strengths
- Demonstrates mastery of curriculum concepts
- Has appropriate scope for a final project
- Applies professional development practices

**Required Technical Elements:**
1. Professional project organization following Python conventions
2. Comprehensive test suite with at least 80% coverage
3. Complete documentation (API docs, user guide, etc.)
4. Proper package structure for installation
5. Version control usage with meaningful commits
6. Error handling and logging
7. Configuration management
8. Performance optimization

**Submission Requirements:**
- Complete Python package with all source files
- Installation/setup instructions
- Test suite and coverage report
- Documentation (code and user)
- Demo or example usage
- Design document explaining architecture

**Grading Rubric:**
- Functionality (30%): Application meets requirements and works reliably
- Code Quality (20%): Follows Python best practices and conventions
- Testing (15%): Comprehensive test suite with good coverage
- Documentation (15%): Clear and complete code and user documentation
- Project Organization (20%): Well-structured codebase following conventions

## Challenge Extensions (Optional)

For students seeking additional challenge, the following extensions can be applied to any assignment:

1. **Advanced Python Features:**
   - Asynchronous programming with asyncio
   - Metaprogramming techniques
   - Python C extensions
   - Advanced memory optimization

2. **External Integration:**
   - Cloud service integration
   - API consumption and creation
   - Database systems (SQL and NoSQL)
   - Container technologies (Docker)

3. **Machine Learning and AI:**
   - Basic ML model implementation
   - Natural language processing
   - Computer vision components
   - Recommendation systems

4. **Deployment and DevOps:**
   - CI/CD pipeline setup
   - Containerization
   - Deployment automation
   - Performance monitoring

Challenge extensions can earn up to 10% bonus points on any assignment.

## Submission Guidelines

For all assignments:

1. Use proper file naming convention: `[StudentName]_PyDE_Module[Number].[extension]`
2. Include a header comment block with:
   - Your name
   - Assignment name
   - Date
   - Brief description
3. Follow PEP 8 style guidelines
4. Include proper documentation:
   - Module docstrings
   - Function/class docstrings
   - Inline comments where necessary
5. Submit code as a Python package or modules
6. Include requirements.txt for dependencies

---

© 2025 Chuck Finch - Fragillidae Software
