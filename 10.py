def date_to_days(_date):
    day, month = map(int, date.split("."))
    days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31]
    total_days = sum(days_in_month[:month]) + day
    return total_days

with open("inputs.txt") as task10:
    lines = task10.readlines()

current_date = lines[0].strip()
current_day = date_to_days(current_date)

n = int(lines[1].strip())
result = []

for i in range(2, 2+n):
    by_parts = lines[i].strip().split()
    number = by_parts[0]
    date = by_parts[1]

    recent_day = date_to_days(date)

    diff = current_day - recent_day

    if diff > 3:
        result.append(number)

with open("outputs.txt") as answer10:
    for every in result:
        answer10.write(every + "\n")
