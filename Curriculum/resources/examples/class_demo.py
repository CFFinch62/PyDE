# ============================================================================
# CLASS DEMO
# ============================================================================
# This program demonstrates object-oriented programming concepts
# Shows: Classes, objects, inheritance, encapsulation, polymorphism
# ============================================================================

import math
from abc import ABC, abstractmethod

class Shape(ABC):
    """Abstract base class for shapes"""
    
    def __init__(self, name):
        self.name = name
    
    @abstractmethod
    def area(self):
        """Calculate area of the shape"""
        pass
    
    @abstractmethod
    def perimeter(self):
        """Calculate perimeter of the shape"""
        pass
    
    def display_info(self):
        """Display shape information"""
        print(f"Shape: {self.name}")
        print(f"Area: {self.area():.2f}")
        print(f"Perimeter: {self.perimeter():.2f}")

class Circle(Shape):
    """Circle class inheriting from Shape"""
    
    def __init__(self, radius):
        super().__init__("Circle")
        self._radius = radius  # Private attribute
    
    @property
    def radius(self):
        """Getter for radius"""
        return self._radius
    
    @radius.setter
    def radius(self, value):
        """Setter for radius with validation"""
        if value <= 0:
            raise ValueError("Radius must be positive")
        self._radius = value
    
    def area(self):
        """Calculate area of circle"""
        return math.pi * self._radius ** 2
    
    def perimeter(self):
        """Calculate circumference of circle"""
        return 2 * math.pi * self._radius
    
    def __str__(self):
        return f"Circle with radius {self._radius}"

class Rectangle(Shape):
    """Rectangle class inheriting from Shape"""
    
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self._width = width
        self._height = height
    
    @property
    def width(self):
        return self._width
    
    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError("Width must be positive")
        self._width = value
    
    @property
    def height(self):
        return self._height
    
    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError("Height must be positive")
        self._height = value
    
    def area(self):
        """Calculate area of rectangle"""
        return self._width * self._height
    
    def perimeter(self):
        """Calculate perimeter of rectangle"""
        return 2 * (self._width + self._height)
    
    def is_square(self):
        """Check if rectangle is a square"""
        return self._width == self._height
    
    def __str__(self):
        return f"Rectangle {self._width}x{self._height}"

class Triangle(Shape):
    """Triangle class inheriting from Shape"""
    
    def __init__(self, a, b, c):
        super().__init__("Triangle")
        # Validate triangle inequality
        if not (a + b > c and a + c > b and b + c > a):
            raise ValueError("Invalid triangle: sides don't satisfy triangle inequality")
        self._a = a
        self._b = b
        self._c = c
    
    def area(self):
        """Calculate area using Heron's formula"""
        s = (self._a + self._b + self._c) / 2
        return math.sqrt(s * (s - self._a) * (s - self._b) * (s - self._c))
    
    def perimeter(self):
        """Calculate perimeter of triangle"""
        return self._a + self._b + self._c
    
    def is_equilateral(self):
        """Check if triangle is equilateral"""
        return self._a == self._b == self._c
    
    def is_isosceles(self):
        """Check if triangle is isosceles"""
        return self._a == self._b or self._a == self._c or self._b == self._c
    
    def __str__(self):
        return f"Triangle with sides {self._a}, {self._b}, {self._c}"

class ShapeManager:
    """Class to manage a collection of shapes"""
    
    def __init__(self):
        self.shapes = []
    
    def add_shape(self, shape):
        """Add a shape to the collection"""
        if isinstance(shape, Shape):
            self.shapes.append(shape)
            print(f"Added {shape}")
        else:
            print("Error: Can only add Shape objects")
    
    def display_all(self):
        """Display information for all shapes"""
        print("\n=== All Shapes ===")
        for i, shape in enumerate(self.shapes, 1):
            print(f"\n{i}. {shape}")
            shape.display_info()
    
    def total_area(self):
        """Calculate total area of all shapes"""
        return sum(shape.area() for shape in self.shapes)
    
    def total_perimeter(self):
        """Calculate total perimeter of all shapes"""
        return sum(shape.perimeter() for shape in self.shapes)
    
    def find_largest_area(self):
        """Find shape with largest area"""
        if not self.shapes:
            return None
        return max(self.shapes, key=lambda x: x.area())

def main():
    print("=== Object-Oriented Programming Demo ===")
    print()
    
    # Create shape manager
    manager = ShapeManager()
    
    try:
        # Create and add different shapes
        print("Creating shapes...")
        
        circle = Circle(5)
        manager.add_shape(circle)
        
        rectangle = Rectangle(4, 6)
        manager.add_shape(rectangle)
        
        square = Rectangle(3, 3)
        manager.add_shape(square)
        
        triangle = Triangle(3, 4, 5)
        manager.add_shape(triangle)
        
        # Display all shapes
        manager.display_all()
        
        # Demonstrate properties and methods
        print("\n=== Shape Properties ===")
        print(f"Circle radius: {circle.radius}")
        print(f"Rectangle is square: {rectangle.is_square()}")
        print(f"Square is square: {square.is_square()}")
        print(f"Triangle is equilateral: {triangle.is_equilateral()}")
        print(f"Triangle is isosceles: {triangle.is_isosceles()}")
        
        # Demonstrate property setters
        print("\n=== Modifying Shapes ===")
        circle.radius = 7
        print(f"Circle radius changed to: {circle.radius}")
        print(f"New circle area: {circle.area():.2f}")
        
        # Demonstrate error handling
        print("\n=== Error Handling ===")
        try:
            circle.radius = -1
        except ValueError as e:
            print(f"Error caught: {e}")
        
        try:
            invalid_triangle = Triangle(1, 1, 10)
        except ValueError as e:
            print(f"Error caught: {e}")
        
        # Demonstrate polymorphism
        print("\n=== Polymorphism Demo ===")
        shapes = [circle, rectangle, triangle]
        for shape in shapes:
            print(f"{shape.name}: Area = {shape.area():.2f}")
        
        # Demonstrate collection operations
        print("\n=== Collection Operations ===")
        print(f"Total area of all shapes: {manager.total_area():.2f}")
        print(f"Total perimeter of all shapes: {manager.total_perimeter():.2f}")
        
        largest = manager.find_largest_area()
        if largest:
            print(f"Shape with largest area: {largest}")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()

# ============================================================================
# EXPECTED OUTPUT:
# === Object-Oriented Programming Demo ===
#
# Creating shapes...
# Added Circle with radius 5
# Added Rectangle 4x6
# Added Rectangle 3x3
# Added Triangle with sides 3, 4, 5
#
# === All Shapes ===
#
# 1. Circle with radius 5
# Shape: Circle
# Area: 78.54
# Perimeter: 31.42
#
# 2. Rectangle 4x6
# Shape: Rectangle
# Area: 24.00
# Perimeter: 20.00
#
# 3. Rectangle 3x3
# Shape: Rectangle
# Area: 9.00
# Perimeter: 12.00
#
# 4. Triangle with sides 3, 4, 5
# Shape: Triangle
# Area: 6.00
# Perimeter: 12.00
#
# === Shape Properties ===
# Circle radius: 5
# Rectangle is square: False
# Square is square: True
# Triangle is equilateral: False
# Triangle is isosceles: False
#
# === Modifying Shapes ===
# Circle radius changed to: 7
# New circle area: 153.94
#
# === Error Handling ===
# Error caught: Radius must be positive
# Error caught: Invalid triangle: sides don't satisfy triangle inequality
#
# === Polymorphism Demo ===
# Circle: Area = 153.94
# Rectangle: Area = 24.00
# Triangle: Area = 6.00
#
# === Collection Operations ===
# Total area of all shapes: 192.94
# Total perimeter of all shapes: 75.42
# Shape with largest area: Circle with radius 7
# ============================================================================ 