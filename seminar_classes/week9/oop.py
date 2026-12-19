# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color
#         self.speed = 0

#     def accelerate(self, amount):
#         self.speed += amount
#         print(f"{self.brand} accelerated to {self.speed} mph")

#     def brake(self):
#         self.speed = 0
#         print(f"{self.brand} stopped.")


# # Creating two independent objects from the same class
# car1 = Car("Hyundai", "Silver")
# car2 = Car("Honda", "Black")

# car1.accelerate(30)
# car2.accelerate(50)
# car1.brake()

# _________________________X_________________________

# class Student:
#     school = "Oxford"  

#     def __init__(self, name):
#         self.name = name  


# s1 = Student("John")
# s2 = Student("Mike")
# print(s1.name, s2.name)
# print(Student.school)

# _________________________X_________________________

# class Robot:
#     laws = "Protect, Obey and Survive"
#     def display(self):
#         print("I am Robot")
#     @classmethod
#     def show_laws(cls):
#         print(cls.laws)
#     @staticmethod
#     def ready():
#         print("Ready!")
# Robot.ready()    

# _________________________X_________________________


# class Robot:
#     def __init__(self, parts):
#         self.parts = parts
#     @classmethod
#     def assemble(cls):
#         parts = ["Head", "Body", "Arms"]
#         return cls(parts)
# robot = Robot.assemble()
# print(robot.parts)

# _________________________X_________________________

# class Robot:
#     def __str__(self):
#         return "Robot is ready"
#     def __repr__(self):
#         return "Robot()"

# obj = Robot()
# print(obj)
# print(repr(obj))

# _________________________X_________________________


# class Human:
#     pass

# humans = []
# human = Human()
# humans.append(human)
# print(len(humans))
# humans.remove(human)
# print(len(humans))

# _________________________X_________________________

import random
random.seed(9)
robots = []
n = random.randint(1, 5)
for _ in range(n):
    robots.append("R")
print(n)
print(robots)
