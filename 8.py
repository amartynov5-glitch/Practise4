days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
with open("input.txt", "r") as task8:
    steps = [int(line) for line in task8.readlines()]

with open("output.txt", "w") as answer8:
    index_of_the_month = 0
    for day in days:
        month_steps = steps[index_of_the_month : index_of_the_month + day]

        current = sum(month_steps) / day
        answer8.write(str(current) + "\n")
        index_of_the_month += day

