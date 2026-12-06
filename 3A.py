t = int(input())

for _ in range(t):
    n = int(input())
    current = n

    while True:
        current = (current + 1) % 1000000

        s = str(current).zfill(6)

        flag = True

        for i in range(3):
            if s[i] != s[5-i]:
                flag = False
                break

        if flag:
            print(s, (current - n) % 1000000)
            break