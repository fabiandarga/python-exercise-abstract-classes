import math
import os
import sys
import unittest

# Pfad zur src Verzeichnis hinzufügen
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

# Import der zu testenden Funktionen und Klassen
from src.main import Circle, Rectangle, Shape, Square, create_shape


class TestShapes(unittest.TestCase):
    def test_abstract_class(self):
        """Test, ob Shape eine abstrakte Klasse ist"""
        with self.assertRaises(TypeError):
            shape = Shape()

    def test_circle(self):
        """Test der Circle-Klasse"""
        radius = 5.0
        circle = Circle(radius)

        # Test Attribut
        self.assertEqual(circle.radius, radius)

        # Test Methoden
        self.assertAlmostEqual(circle.area(), math.pi * radius**2)
        self.assertAlmostEqual(circle.perimeter(), 2 * math.pi * radius)

        # Test Info-Methode
        info = circle.info()
        self.assertIn("Circle", info)
        self.assertIn(f"radius {radius}", info)
        self.assertIn(f"Area = {circle.area():.2f}", info)
        self.assertIn(f"Perimeter = {circle.perimeter():.2f}", info)

    def test_rectangle(self):
        """Test der Rectangle-Klasse"""
        length, width = 4.0, 6.0
        rectangle = Rectangle(length, width)

        # Test Attribute
        self.assertEqual(rectangle.length, length)
        self.assertEqual(rectangle.width, width)

        # Test Methoden
        self.assertEqual(rectangle.area(), length * width)
        self.assertEqual(rectangle.perimeter(), 2 * (length + width))

        # Test Info-Methode
        info = rectangle.info()
        self.assertIn("Rectangle", info)
        self.assertIn(f"length {length}", info)
        self.assertIn(f"width {width}", info)
        self.assertIn(f"Area = {rectangle.area():.2f}", info)
        self.assertIn(f"Perimeter = {rectangle.perimeter():.2f}", info)

    def test_square(self):
        """Test der Square-Klasse"""
        side = 3.0
        square = Square(side)

        # Test, ob Square von Rectangle erbt
        self.assertTrue(isinstance(square, Rectangle))

        # Test Attribute (geerbt von Rectangle)
        self.assertEqual(square.length, side)
        self.assertEqual(square.width, side)

        # Test Methoden (geerbt von Rectangle)
        self.assertEqual(square.area(), side * side)
        self.assertEqual(square.perimeter(), 4 * side)

        # Test Info-Methode (überschrieben)
        info = square.info()
        self.assertIn("Square", info)
        self.assertIn(f"side length {side}", info)
        self.assertIn(f"Area = {square.area():.2f}", info)
        self.assertIn(f"Perimeter = {square.perimeter():.2f}", info)

    def test_create_shape_circle(self):
        """Test der Factory-Funktion für Circle"""
        radius = 3.0
        shape = create_shape("circle", radius=radius)

        self.assertIsInstance(shape, Circle)
        self.assertEqual(shape.radius, radius)

    def test_create_shape_rectangle(self):
        """Test der Factory-Funktion für Rectangle"""
        length, width = 4.0, 6.0
        shape = create_shape("rectangle", length=length, width=width)

        self.assertIsInstance(shape, Rectangle)
        self.assertEqual(shape.length, length)
        self.assertEqual(shape.width, width)

    def test_create_shape_square(self):
        """Test der Factory-Funktion für Square"""
        side = 3.0
        shape = create_shape("square", side=side)

        self.assertIsInstance(shape, Square)
        self.assertEqual(shape.length, side)
        self.assertEqual(shape.width, side)

    def test_create_shape_invalid(self):
        """Test der Factory-Funktion mit ungültigem Typ"""
        with self.assertRaises(ValueError):
            create_shape("triangle", a=3, b=4, c=5)


if __name__ == "__main__":
    unittest.main()
