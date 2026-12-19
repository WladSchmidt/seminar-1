# Week9_Inheritance


# Parent class (base class)
class Inhabitant:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)


# Child class inheriting from Inhabitant
class Robot(Inhabitant):
    def __init__(self, name, model):
        super().__init__(name)  # Reuses parent's __init__
        self.model = model

    def charge(self):
        print(self.name, "is charging.")


# Child class inheriting from Inhabitant
class Human(Inhabitant):
    def __init__(self, name, age):
        super().__init__(name)  # Reuses parent's __init__
        self.age = age

    def eat(self):
        print(self.name, "is eating.")


# Planet class
class Planet:
    def __init__(self):
        self.inhabitants = []


# Create objects
robot = Robot("Alpha", "RX100")
human = Human("John", 25)
earth = Planet()

# Call inherited methods
robot.display()
human.display()

# Access additional attributes
print("Robot model:", robot.model)
print("Human age:", human.age)

# Call child-specific methods
robot.charge()
human.eat()

# Add objects to the planet
earth.inhabitants.append(robot)
earth.inhabitants.append(human)
print("Total inhabitants:", len(earth.inhabitants))