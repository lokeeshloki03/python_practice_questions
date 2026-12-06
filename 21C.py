r, s = map(int, input().split())
n = int(input())

seats = []

for i in range(r):
    row = []

    for j in range(s):
        row.append(0)

    seats.append(row)

letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

for i in range(n):
    a = input().split()

    if a[0] == "BOOK":
        row = letters.index(a[1])
        seat = int(a[2]) - 1
        count = int(a[3])

        if seat + count > s:
            print("FAILED")
        else:
            free = True

            for j in range(seat, seat + count):
                if seats[row][j] == 1:
                    free = False

            if free:
                for j in range(seat, seat + count):
                    seats[row][j] = 1

                print("BOOKED", a[1] + str(seat + 1),
                      "to", a[1] + str(seat + count))
            else:
                print("FAILED")

    else:
        count = int(a[1])
        booked = False

        for row in range(r):
            for seat in range(s - count + 1):
                free = True

                for j in range(seat, seat + count):
                    if seats[row][j] == 1:
                        free = False

                if free and not booked:
                    for j in range(seat, seat + count):
                        seats[row][j] = 1

                    print("BEST", letters[row] + str(seat + 1),
                          "to", letters[row] + str(seat + count))

                    booked = True

        if not booked:
            print("HOUSEFULL")

for i in range(r):
    line = ""

    for j in range(s):
        if seats[i][j] == 1:
            line += "X"
        else:
            line += "."

    print(letters[i], line)