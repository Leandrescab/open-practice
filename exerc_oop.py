# from abc import ABC, abstractmethod

# class Animal(ABC):
#     @abstractmethod
#     def make_sound(self):
#         pass

# class Dog(Animal):
#     def make_sound(self):
#         return "Bark!"

# class Cat(Animal):
#     def make_sound(self):
#         return "Meow!"


# dog= Dog()
# print(dog.make_sound())

# cat = Cat()
# print(cat.make_sound())


# testing
# from abc import ABC, abstractmethod

# class Flyable(ABC):
#     @abstractmethod
#     def fly(self):
#         pass

# class Bird(Flyable):
#     def fly(self):
#         return "Flying"

# eagle = Bird()
# print(eagle.fly())


# USING INTERFACES EXAMPLE ###
# Define the interface
# from abc import ABC, abstractmethod

# class Sensor(ABC):
#     @abstractmethod
#     def read_data(self):
#         """Read current sensor value"""
#         pass

#     @abstractmethod
#     def calibrate(self):
#         """Calibrate the sensor"""
#         pass


# # Implement specific sensors
# class PressureSensor(Sensor):
#     def __init__(self, location):
#         self.location = location

#     def read_data(self):
#         return f"Pressure at {self.location}: 45.2 bar"

#     def calibrate(self):
#         return f"Calibrating pressure sensor at {self.location}...Done"

# class TemperatureSensor(Sensor):
#     def __init__(self, location):
#         self.location = location

#     def read_data(self):
#         return f"Temperature at {self.location}: 78.5 C"

#     def calibrate(self):
#         return f"Calibrating temperature sensor at {self.location}... Done"


# def monitor(sensor:Sensor):
#     print(sensor.read_data())
#     sensor.calibrate()

# ps = PressureSensor("Platform A")
# ts = TemperatureSensor ("Platform B")
# monitor(ps)
# monitor(ts)


# POLYMORPHISM EXAMPLE 1

# from abc import ABC, abstractmethod

# class Shape:

#     @abstractmethod
#     def area(self):
#          pass


# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return 3.14 * self.radius**2

# class Square(Shape):
#     def __init__(self, side):
#         self.side = side

#     def area(self):
#         return self.side**2

# class Triangle(Shape):
#     def __init__(self, base, height):
#         self.base = base
#         self.height = height

#     def area(self):
#         return (self.base * self.height)/2

# class Pizza(Circle):
#     def __init__(self, topping, radius):
#         super().__init__(radius) # the radius attribute is already defined in the parent class Circle, so here we load it with the radius
#         self.topping = topping


# shapes = [Circle(4), Square(5), Triangle(6,7), Pizza("pepperoni", 15)]


# for shape in shapes:
#     print(f"{shape.area()} cm2")


# Polymorphism Example 2

from abc import ABC, abstractmethod

class Shape:
    @abstractmethod
    def area():
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius**2

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side**2


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return (self.base * self.height)/2


def calculate_area(shape: Shape):
    print(shape.area())

circle1 = Circle(2)
square1 = Square(5)
triangle = Triangle(4,4)

calculate_area(circle1)
calculate_area(square1)
calculate_area(triangle)









# AGGREGATION EXAMPLE:

# class Sensor:
#     def __init__(self, sensor_type):
#         self.sensor_type = sensor_type

# class Platform:
#     def __init__(self, name):
#         self.name = name
#         self.sensors = []

# temp_sensor1 = Sensor("Temperature")
# press_sensor1 = Sensor("Pressure")

# platform1 = Platform("Bravo")

# platform1.sensors.append(temp_sensor1)
# platform1.sensors.append(press_sensor1)

# for sensor in platform1.sensors:
#     print(sensor.sensor_type)


# # COMPOSITION

# class Logger:
#     def __init__(self):
#         self.logs = []

#     def log(self, message):
#         self.message = message
#         self.logs.append(self.message)


# class Well:
#     def __init__(self, name):
#         self.name = name
#         self.logger = Logger()


# well1 = Well("SAD-02")

# well1.logger.log("prod1")
# well1.logger.log("prod2")
# well1.logger.log("prod3")

# for log in well1.logger.logs:
#     print(log)
