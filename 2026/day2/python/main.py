# https://adventofcode.com/2026/day/2

# Read file as list of chars
with open("input.txt", "r") as f:
    input = list(f.read())

# Reference
# Path: roygbvroygbv..

print(f"{input=}")

# Distances table
# i.e. { "<from><to>": <distance>, ... }
distances = {
    # From red
    "rr": 6,
    "ro": 1,
    "ry": 2,
    "rg": 3,
    "rb": 4,
    "rv": 5,

    # From Orange
    "or": 5,
    "oo": 6,
    "oy": 1,
    "og": 2,
    "ob": 3,
    "ov": 4,

    # From Yellow
    "yr": 4,
    "yo": 5,
    "yy": 6,
    "yg": 1,
    "yb": 2,
    "yv": 3,

    # From Green
    "gr": 3,
    "go": 4,
    "gy": 5,
    "gg": 6,
    "gb": 1,
    "gv": 2,

    # From Blue
    "br": 2,
    "bo": 3,
    "by": 4,
    "bg": 5,
    "bb": 6,
    "bv": 1,

    # From Violet
    "vr": 1,
    "vo": 2,
    "vy": 3,
    "vg": 4,
    "vb": 5,
    "vv": 6
}

# Prepend "r" because the robot always starts with "r"
input.insert(0, "r")

# Add up the distances for each <from><to> (i.e. <index><index+1>)
def calculate_distance(program):
    distance = 0
    for idx, _ in enumerate(program):
        try:
            # print("Move", f"{input[idx]}{input[idx+1]}", distances[f"{input[idx]}{input[idx+1]}"])
            distance += distances[f"{program[idx]}{program[idx+1]}"]
        except IndexError:
            pass
    
    return distance

# --- part 1 ----

answer1 = calculate_distance(input)
print(f"{answer1=}")

# --- part 2 ----

# Count each colours
# i.e. { <colour-1>: <count>, ..., <colour-n>: <count> }
from collections import Counter
colour_count = Counter(input)

# Recreate 'program' from the counts, enumerating each colour
# the number of times it appears, from the highest to lowest distance
# i.e. r = 6, v = 5, v = 4, g = 3, y = 2, o = 1
answer2_program = \
    f"{'r' * colour_count['r']}" \
    f"{'v' * colour_count['v']}" \
    f"{'b' * colour_count['b']}" \
    f"{'g' * colour_count['g']}" \
    f"{'y' * colour_count['y']}" \
    f"{'o' * colour_count['o']}"

answer2 = calculate_distance(answer2_program)
print(f"{answer2=}")