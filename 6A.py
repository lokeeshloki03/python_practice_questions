s = input()

keys = {
    '2': 'abc',
    '3': 'def',
    '4': 'ghi',
    '5': 'jkl',
    '6': 'mno',
    '7': 'pqrs',
    '8': 'tuv',
    '9': 'wxyz'
}

result = []
total = 0
previous = ''

for ch in s:

    if ch == ' ':
        result.append('0')
        total += 1
        previous = ''
        continue

    for key in keys:
        if ch in keys[key]:
            pos = keys[key].index(ch) + 1
            result.append(key * pos)
            total += pos

            if previous == key:
                total += 2

            previous = key
            break

print(" ".join(result))
print(total)