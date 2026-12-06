n = int(input())

inside = {}
total = 0

for i in range(n):
    action, car, time = input().split()

    h = int(time[:2])
    m = int(time[3:])

    minutes = h * 60 + m

    if action == "IN":
        if car in inside:
            print(car, "ALREADY INSIDE")
        else:
            inside[car] = minutes

    else:
        if car not in inside:
            print(car, "NOT FOUND")
        else:
            duration = minutes - inside[car]

            hours = (duration + 59) // 60
            fee = 20 + (hours - 1) * 10

            print(car, "paid", fee, "for", duration, "min")

            total += fee
            del inside[car]

print("Still inside:", len(inside))
print("Collected:", total)