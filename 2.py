with open("input.txt", "r") as task2:
    lines = task2.readlines()
with open("output.txt", "w") as answer2:
    for line in lines:
        if line.startswith(("A" , "a")):
            answer2.write(line)
