n = int(input())
a = list(map(int, input().split()))

seen = []
proxy = 0

for x in a:
    if x < 1 or x > n:
        proxy += 1
    elif x in seen:
        proxy += 1
    else:
        seen.append(x)

absent = []

for i in range(1, n + 1):
    if i not in seen:
        absent.append(i)

if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)

print("Proxy:", proxy)