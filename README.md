# Übung: Geometrische Formen mit Klassen und Vererbung

## Beschreibung

In dieser Übung wirst du das Konzept von Klassen und Vererbung in Python anwenden, um eine Hierarchie von geometrischen Formen zu implementieren.

## Setup

1. Es wird Python > 3.5 benötigt.
2. Dieses Repository klonen
   `git clone https://github.com/fabiandarga/python-exercise-files.git`

## Diese Übung enthält Tests

Indem du die Tests startest, kannst du den Fortschritt deiner Arbeit sehen.

### Windows

Die Tests starten:
`run_tests.bat`

### Linux/macOS

Berechtigung setzen:
`chmod u+x run_tests.sh`

Tests starten:
`./run_tests.sh`

### Universell

Die Tests können auch über Python gestartet werden:
`python -m unittest discover tests -v`

## Aufgabe

Du sollst eine Klassenhierarchie für geometrische Formen implementieren:

1. Erstelle eine Basisklasse `Shape` mit:
    - Einer abstrakten Methode `area()`, die von allen Unterklassen implementiert werden muss
    - Einer abstrakten Methode `perimeter()`, die von allen Unterklassen implementiert werden muss
    - Einer Methode `info()`, die eine Beschreibung der Figur mit Name, Fläche und Umfang zurückgibt

2. Erstelle die Unterklasse `Circle` mit:
    - Attribut `radius` (wird im Konstruktor übergeben)
    - Implementierung der Methoden `area()` und `perimeter()`
    - Overriding der Methode `info()` um zusätzlich den Radius anzuzeigen

3. Erstelle die Unterklasse `Rectangle` mit:
    - Attributen `length` und `width` (werden im Konstruktor übergeben)
    - Implementierung der Methoden `area()` und `perimeter()`
    - Overriding der Methode `info()` um zusätzlich Länge und Breite anzuzeigen

4. Erstelle die Unterklasse `Square`, die von `Rectangle` erbt, mit:
    - Einem vereinfachten Konstruktor, der nur einen `side` als Parameter nimmt
    - Die Funktionalität für Fläche und Umfang soll von `Rectangle` geerbt werden
    - Overriding der Methode `info()` um eine passende Beschreibung als Quadrat zurückzugeben

5. Erstelle eine Funktion `create_shape(shape_type, **kwargs)`, die:
    - Eine neue Instanz einer geometrischen Figur erstellt basierend auf dem Parameter `shape_type`
    - Die Parameter für die Figur werden als Keyword-Argumente übergeben
    - Gültige Werte für `shape_type` sind: "circle", "rectangle" und "square"
    - Bei ungültigem Typ soll eine `ValueError` Exception geworfen werden

## Formeln

- Kreis:
    - Fläche = π \* radius²
    - Umfang = 2 \* π \* radius

- Rechteck:
    - Fläche = länge \* breite
    - Umfang = 2 \* (länge + breite)

- Quadrat (Spezialfall eines Rechtecks):
    - Fläche = seite²
    - Umfang = 4 \* seite

## Hinweise

- Verwende `import math` für die Konstante `math.pi`
- Nutze die Vererbungshierarchie effektiv, um Code-Duplikation zu vermeiden
- Beachte, dass die Methode `info()` für jede Figur spezifische Informationen enthalten soll
- Die Funktion `create_shape()` soll das Factory-Pattern implementieren
- Für die abstrakte Basisklasse kannst du entweder das `abc`-Modul verwenden oder eine einfache Implementierung mit `NotImplementedError`

## Beispiel

```python
# Ein Beispiel für die Verwendung der Klassen
circle = Circle(5)
print(circle.info())
# Ausgabe: "Circle with radius 5.0: Area = 78.54, Perimeter = 31.42"

rectangle = Rectangle(4, 6)
print(rectangle.info())
# Ausgabe: "Rectangle with length 4.0 and width 6.0: Area = 24.00, Perimeter = 20.00"

square = Square(3)
print(square.info())
# Ausgabe: "Square with side length 3.0: Area = 9.00, Perimeter = 12.00"

# Verwendung der Factory-Funktion
shape = create_shape("circle", radius=3)
print(shape.info())
# Ausgabe: "Circle with radius 3.0: Area = 28.27, Perimeter = 18.85"
```
