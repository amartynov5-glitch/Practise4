import os

with open("input.txt", "r") as task9:
    lines = task9.readlines()

if not os.path.exists("simple"):
    os.makedirs("simple")

with open("simple/output.txt", "w") as answer9:
    for i, line in enumerate(lines):
        if i % 2 != 0:
            answer9.write(line)