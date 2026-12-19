WIDTH = int(input())
HEIGHT = int(input())
CELL_SIZE = int(input())

max_x = WIDTH - 3 * CELL_SIZE
max_y = HEIGHT - CELL_SIZE

print(max_x, max_y)