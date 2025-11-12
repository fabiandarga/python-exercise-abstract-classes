import math
from abc import ABC, abstractmethod


# TODO: Implementiere die abstrakte Basisklasse Shape
class Shape(ABC):
    # Abstrakte Funktion "area"
    # Abstrakte Funktion "perimeter "
    # Funktion "info"
    pass


# TODO: Implementiere die Klasse Circle, die von Shape erbt
class Circle:
    pass


# TODO: Implementiere die Klasse Rectangle, die von Shape erbt
class Rectangle:
    pass


# TODO: Implementiere die Klasse Square, die von Rectangle erbt
class Square:
    pass


# TODO: Implementiere die Factory-Funktion create_shape
def create_shape(shape_type, **kwargs):
    pass
