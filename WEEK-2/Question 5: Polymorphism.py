class Circle:

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Rectangle:

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


radius = float(input("Enter Circle Radius: "))
circle = Circle(radius)

length = float(input("Enter Rectangle Length: "))
width = float(input("Enter Rectangle Width: "))
rectangle = Rectangle(length, width)

print("Circle Area:", circle.area())
print("Rectangle Area:", rectangle.area())