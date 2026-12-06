n = int(input())
a = input().split()

seen = {}
left = 0
best = 0
start = 0

for right in range(n):
    song = a[right].lower()

    if song in seen and seen[song] >= left:
        left = seen[song] + 1

    seen[song] = right

    length = right - left + 1

    if length > best:
        best = length
        start = left

print(best)

for i in range(start, start + best):
    print(a[i], end=" ")

print()