with open("input.txt", "r") as task6:
    lines = task6.readlines()

with open ("output.txt", "w") as answer6:
    n = int(lines[0].strip())
    try:
        if len(lines) - 1 == n:
            answer6.write("YES")
        else:
            answer6.write("NO")
    except ValueError:
        answer6.write("ERROR")