a = input().upper().split()

codes = ["T", "C", "S", "V", "P"]
names = ["Tea", "Coffee", "Samosa", "Vada", "Puff"]
prices = [10, 15, 12, 8, 20]

count = [0, 0, 0, 0, 0]
invalid = 0
total = 0

for x in a:
    if x in codes:
        i = codes.index(x)
        count[i] += 1
    else:
        invalid += 1

for i in range(5):
    if count[i] > 0:
        amount = count[i] * prices[i]
        total += amount
        print(names[i], "x", count[i], "=", amount)

print("Invalid codes:", invalid)
print("Total:", total)