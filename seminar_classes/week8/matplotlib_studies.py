import matplotlib.pyplot as plt

# x = [0, 20, 40, 60, 80, 100]
# y = [0, 20, 40, 60, 80, 100]


# plt.xlabel("X")
# plt.ylabel("Y", rotation =0)


# plt.plot(x, y, 'ro-')
# plt.show()

#_________________X________________

# def square():
#     # Pontos: (2,2) -> (6,2) -> (6,6) -> (2,6) -> volta ao (2,2) para fechar
#     x = [2, 6, 6, 2, 2]
#     y = [2, 2, 6, 6, 2]

#     plt.plot(x, y, 'ro-')  # Linha azul contínua com bolinhas nos vértices

#     # Garante que os eixos tenham a mesma proporção (senão o quadrado parece um retângulo)
#     plt.axis('equal')

#     plt.show()


# square()


# Draw the inner square: red, dotted, circle markers.
def small():
    x = [3, 4, 4, 3, 3]
    y = [3, 3, 4, 4, 3]
    plt.plot(x, y, "ro:")
    print("Small square added.")

# Draw the middle square: green, dashed, square markers.
def medium():
    x = [2, 5, 5, 2, 2]
    y = [2, 2, 5, 5, 2]
    plt.plot(x, y, "gs--")
    print("Medium square added.")

# Draw the outer square: blue, solid, pentagon markers.
def large():
    x = [1, 6, 6, 1, 1]
    y = [1, 1, 6, 6, 1]
    plt.plot(x, y, "bp-")
    print("Large square added.")

if __name__ == "__main__":
    small()
    medium()
    large()
    plt.axis("equal")
    plt.show()