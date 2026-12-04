# https://adventofcode.com/2026/day/3

# Read file as list
# (use .read().splitlines() to remove the newlines)
with open("input.txt", "r") as f:
    input = f.read().splitlines()

# print(f"{input=}")

# Load grid into a dictionnary of (x,y) coordinates keys
# The value is True is there's a tree, False otherwise
grid = {}
for y, row in enumerate(input):
    for x, ch in enumerate(row):
        grid[(x, y)] = True if ch == "#" else False

# Know our limits for traversal in readable vars
size_x = len(input[0])  # Number of chars on any row
size_y = len(input)     # Number of rows

# print(f"{grid=}")
# print(f"{size_x=}")
# print(f"{size_y=}")

# --- part 1 ----

answer1 = 0

# x0,y0 --- x1,y0
#  |          |
#  |          |
# x0,y1 --- x1,y1

for point, _ in grid.items():
    # The top-left corner of a potential square
    x0, y0 = point

    # If that's a tree
    if grid[x0, y0]:

        # Grow x0 and y0 both ways the same distance
        # if all other 3 coordonates are trees, it's a square
        for offset in range(1, size_x - x0):
            x1 = x0 + offset
            y1 = y0 + offset

            # top-right, bottom-left, bottom-right
            if (x1, y0) in grid and (x0, y1) in grid and (x1, y1) in grid:
                if grid[x1, y0] and grid[x0, y1] and grid[x1, y1]:
                    # print(f"Square at: {x0, y0}, {x1, y0}, {x0, y1}, {x1, y1}")
                    answer1 += 1

print(f"{answer1=}")

# --- part 2 ----

answer2 = 0

# p1x,p1y --- p2x,p2y
#  |          |
#  |          |
# p3x,p3y --- p4x,p4y

for point, _ in grid.items():
    # The top-left corner of a potential square
    p1x, p1y = point

    # If that's a tree
    if grid[p1x, p1y]:

        # Grow outwards the same distance up to the max_x
        for offset in range(1, size_x - p1x):

            # The number of possible rotations (angles) are size_x (or size_y) minus 1
            # e.g.:
            
            # 2x2 (1 rotation)
            # ##
            # ##

            # 3x2 (2 rotations)
            # #.#       .#.
            # ...  and  #.#
            # #.#       .#.

            for angle in range(0, size_x - 1):
                p2x, p2y = p1x + offset, p1y + angle
                p3x, p3y = p1x - angle, p1y + offset
                p4x, p4y = p1x + offset - angle, p1y + offset + angle

                if (p2x, p2y) in grid and (p3x, p3y) in grid and (p4x, p4y) in grid:
                    if grid[p2x, p2y] and grid[p3x, p3y] and grid[p4x, p4y]:
                        # print(f"Square at: {p1x, p1y}, {p2x, p2y}, {p3x, p3y}, {p4x, p4y}")
                        answer2 += 1

print(f"{answer2=}")