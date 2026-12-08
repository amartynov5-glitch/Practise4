with open("input.txt", "r", encoding="utf-8") as task1:
    text = task1.read()
    upper = text.upper()
with open("output.txt", "w", encoding="utf-8") as answer:
    answer.write(upper)
