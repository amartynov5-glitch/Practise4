with open("input.txt", "r") as task7:
    lines = task7.readlines()

with open("input.txt", "w") as answer7:
    for line in lines:
            if int(line) != 100:
                answer7.write(line)
            else:
                continue
