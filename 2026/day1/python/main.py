# https://adventofcode.com/2026/day/1

import math
from collections import Counter

# Read file as list
# (use .read().splitlines() to remove the newlines)
with open("input.txt", "r") as f:
    input = f.read().splitlines()

# Count IDs
# i.e. { <id1>: <count>, ..., <idn>: <count> }
counts = Counter(input)
print(f"{counts=}")

# --- part 1 ----

# Top 3 most common IDs (IDs (keys) are str)
# i.e. [("<id1>", <count>), ("<id2>"", <count>), ("<id3>", <count>)]
top = counts.most_common(3)

# Answer the product of the top 3 IDs
answer1 = math.prod([int(id) for id, _ in top])

print(f"{top=}")
print(f"{answer1=}")

# --- part 2 ----

# Bottom 3 less common IDs (IDs (keys) are str)
# Use .most_common() w/o an argument to return all elements, keep the last 3
bottom = counts.most_common()[-3:]

# Answer the product of the bottom 3 IDs
answer2 = math.prod([int(id) for id, _ in bottom])

print(f"{bottom=}")
print(f"{answer2=}")