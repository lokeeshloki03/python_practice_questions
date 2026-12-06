a = input().split()

total = 0
wickets = 0
runs = 0
balls = 0
over = 1

for x in a:

    if x == "Wd" or x == "Nb":
        total += 1
        runs += 1

    else:
        balls += 1

        if x == "W":
            wickets += 1
        else:
            total += int(x)
            runs += int(x)

    if balls == 6:
        print("Over", str(over) + ":",
              runs, "runs, Score",
              str(total) + "/" + str(wickets))

        over += 1
        balls = 0
        runs = 0

if balls > 0:
    print("Over", over, "(" + str(balls), "balls):",runs, "runs, Score",str(total) + "/" + str(wickets))