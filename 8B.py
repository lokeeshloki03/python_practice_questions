n = int(input())
a = list(map(int, input().split()))

count = 1
best = 1
start = 1
best_start = 1

for i in range(1, n):
    if a[i] > a[i - 1]:
        count += 1
    else:
        count = 1
        start = i + 1

    if count > best:
        best = count
        best_start = start

print(best, best_start)