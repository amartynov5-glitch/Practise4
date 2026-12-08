with open("input.txt", "r") as task4:
    lines = task4.readlines()

with open("output.txt", "w") as answer4:
    for line in lines:
        cleanline = line.strip('\n')
        if len(cleanline) > 20:
            answer4.write(line)