import numpy as np


def positional_encoding(position, dimension):
    encoding = np.zeros(dimension)

    for i in range(dimension):
        angle = position / (10000 ** (2 * (i // 2) / dimension))

        if i % 2 == 0:
            encoding[i] = np.sin(angle)
        else:
            encoding[i] = np.cos(angle)

    return encoding


for position in range(3):
    print(f"Position {position}:")
    print(positional_encoding(position, 4))
    print()
