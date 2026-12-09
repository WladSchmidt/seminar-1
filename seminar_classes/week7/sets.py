# observations = ["Car", "Bike", "Car"]
# print(observations[0])
# unique = set(observations)
# print(len(unique))
# print(unique)
# print(unique[0]) # Does not support index

# _____________________X______________________

# fruits = ["Apple", "Banana", "Orange"]
# unique_fruits = set(fruits)
# print("Orange" in fruits)        # True
# print("Orange" in unique_fruits) # True

# _____________________X______________________


usage = {("Chrome", 10), ("Edge", 3)}
usage.add(("Opera", 1))
usage.add(("Edge", 3))
usage.add(("Edge", 3))
print(usage)
usage.remove(("Edge", 3))
print(usage)


