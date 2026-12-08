text = ""
with open("input.txt", "r") as task3:
    lines = task3.readlines()

    for line in lines:
        text += line[0]

with open("output.txt", "w") as answer3:
    answer3.write(text)