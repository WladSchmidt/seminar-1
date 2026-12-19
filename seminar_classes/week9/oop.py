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

class Student:
    school = "Oxford"  

    def __init__(self, name):
        self.name = name  


s1 = Student("John")
s2 = Student("Mike")
print(s1.name, s2.name)
print(Student.school)