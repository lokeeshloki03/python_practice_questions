date = input()

day = int(date[:2])
month = int(date[3:])

days = [31, 28, 31, 30, 31, 30,
        31, 31, 30, 31, 30, 31]

week = ["Thursday", "Friday", "Saturday",
        "Sunday", "Monday", "Tuesday", "Wednesday"]

if month < 1 or month > 12:
    print("Invalid Date")

elif day < 1 or day > days[month-1]:
    print("Invalid Date")

else:
    total = day

    for i in range(month-1):
        total += days[i]

    name = week[(total-1) % 7]

    if name == "Saturday" or name == "Sunday":
        print(name, "Day", total, "Holiday")
    else:
        print(name, "Day", total, "Working")