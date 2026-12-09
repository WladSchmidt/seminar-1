import matplotlib.pyplot as plt

x = [0, 2, 4, 6, 8, 10]
y = [0, 20, 15, 30, 40, 80]

plt.xlabel("X")
plt.ylabel("Y", rotation =0)

plt.plot(x, y)
plt.show()