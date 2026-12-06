s = input().strip()

types = len(set(s))

seen = {}
left = 0
count = 0

best = len(s) + 1
start = 0

for right in range(len(s)):
    ch = s[right]

    if ch not in seen:
        seen[ch] = 0

    seen[ch] += 1

    if seen[ch] == 1:
        count += 1

    while count == types:
        length = right - left + 1

        if length < best:
            best = length
            start = left

        old = s[left]
        seen[old] -= 1

        if seen[old] == 0:
            count -= 1

        left += 1

print(best, start + 1)
print(s[start:start + best])