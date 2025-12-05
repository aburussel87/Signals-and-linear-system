class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)
    # for print(object)
    def __str__(self):
        return f"Rectangle({self.length} x {self.width}, area={self.area()})"

    # Comparison magic methods (based on area)
    def __eq__(self, other):
        if isinstance(other, Rectangle):
            return self.area() == other.area()
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Rectangle):
            return self.area() < other.area()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Rectangle):
            return self.area() <= other.area()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Rectangle):
            return self.area() > other.area()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Rectangle):
            return self.area() >= other.area()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Rectangle):
            return self.area() != other.area()
        return NotImplemented

    # Operator overloading: + (combine areas)
    def __add__(self, other):
        if isinstance(other, Rectangle):
            new_area = self.area() + other.area()
            ratio = self.length / self.width
            new_width = (new_area / ratio) ** 0.5
            new_length = ratio * new_width
            return Rectangle(new_length, new_width)
        return NotImplemented

    # Operator overloading: * (scale rectangle)
    def __mul__(self, factor):
        if isinstance(factor, (int, float)):
            return Rectangle(self.length * factor, self.width * factor)
        return NotImplemented

    # Make rectangle callable (prints info)
    def __call__(self):
        print(f"Rectangle: {self.length} x {self.width}, Area: {self.area()}, Perimeter: {self.perimeter()}")



r1 = Rectangle(4, 5)
r2 = Rectangle(3, 10)
r3 = Rectangle(2, 2)

print(r1)  # Rectangle(4 x 5, area=20)
print(r2)  # Rectangle(3 x 10, area=30)
print(r3)  # Rectangle(2 x 2, area=4)

# Comparisons
print(r1 == r2)   # False
print(r1 < r2)    # True
print(r1 >= r3)   # True

# Operator overloading
r4 = r1 + r3      # combine areas
print(r4)         # New rectangle with combined area

r5 = r1 * 2       # scale rectangle
print(r5)         # Rectangle(8 x 10, area=80)

# Callable
r1()              # Rectangle: 4 x 5, Area: 20, Perimeter: 18
