import math
from abc import ABC, abstractmethod


# TODO: Implementiere die abstrakte Basisklasse Shape
class Shape(ABC):

    # Abstrakte Funktion "area"
    @abstractmethod
    def area(self) -> float:
        pass

    # Abstrakte Funktion "perimeter "
    @abstractmethod
    def perimeter(self) -> float:
        pass

    # Funktion "info"
    def info(self) -> str:
        return f"Area = {self.area():.2f} Perimeter = {self.perimeter():.2f}"


# TODO: Implementiere die Klasse Circle, die von Shape erbt
class Circle(Shape):
    radius: float

    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius**2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius

    def info(self) -> str:
        return f"Circle with radius {self.radius}:" + super().info()

# TODO: Implementiere die Klasse Rectangle, die von Shape erbt
class Rectangle(Shape):
    length: float
    width: float

    def __init__(self, length: float, width: float) -> None:
        self.length = length
        self.width = width

    def area(self) -> float:
        return self.length * self.width

    def perimeter(self) -> float:
        return 2 * (self.length + self.width)

    def info(self) -> str:
        return f"Rectangle with length {self.length} and width {self.width}:" + super().info()


# TODO: Implementiere die Klasse Square, die von Rectangle erbt
class Square(Rectangle):
    def __init__(self, length: float) -> None:
        super().__init__(length, length)

    def info(self) -> str:
        return f"Square width side length {self.length}:" + super().info()


# TODO: Implementiere die Factory-Funktion create_shape
def create_shape(shape_type, **kwargs):
    if shape_type == "circle":
        if "radius" not in kwargs:
            print("radius argument missing")
            return
        return Circle(kwargs["radius"])

    if shape_type == "rectangle":
        if "length" not in kwargs or "width" not in kwargs:
            print("length or width argument missing")
            return
        return Rectangle(kwargs["length"], kwargs["width"])

    if shape_type == "square":
        if "side" not in kwargs:
            print("length argument missing")
            return
        return Square(kwargs["side"])

    print("Diese Shape wurde nicht erkannt")
    raise ValueError("Shape name invalid")

# create_shape("circle", radius=4)
# create_shape("rectangle", length=4, width=5)
# create_shape("square", side=4)
# create_shape("triangle", length=4)
