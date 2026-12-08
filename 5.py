with open("input.txt", "r") as task5:
    lines = task5.readlines()

with open("output.txt", "w") as answer5:

    try:
        a = int(lines[0].strip())
        b = int(lines[1].strip())
        c = int(lines[2].strip())

        result = a / b + c

        answer5.write(str(result))

    except ZeroDivisionError:
        answer5.write("division by 0")

    except ValueError:
        answer5.write("data error")