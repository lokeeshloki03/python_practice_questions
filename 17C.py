n = int(input())

topper = "none"
highest = -1

for i in range(n):
    data = input().split()

    name = data[0]
    marks = list(map(int, data[1:]))

    failed = 0
    position = -1

    for j in range(5):
        if marks[j] < 35:
            failed += 1
            position = j

    result = "FAIL"

    if failed == 0:
        result = "PASS"

    elif failed == 1 and marks[position] >= 30:
        marks[position] = 35
        result = "PASS (Grace)"

    total = sum(marks)

    print(name + ": Total", total, ",", result)

    if result != "FAIL" and total > highest:
        highest = total
        topper = name

print("Topper:", topper)