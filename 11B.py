n, b = map(int, input().split())
a = list(map(int, input().split()))

freq = {0: 1}
earliest = {0: 0}

prefix = 0
count = 0
longest = 0

for i in range(1, n + 1):
    prefix += a[i - 1]
    need = prefix - b

    if need in freq:
        count += freq[need]
        length = i - earliest[need]

        if length > longest:
            longest = length

    if prefix in freq:
        freq[prefix] += 1
    else:
        freq[prefix] = 1
        earliest[prefix] = i

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)