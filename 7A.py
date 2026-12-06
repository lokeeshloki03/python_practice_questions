p = int(input())
n = int(input())

a = input().split()

used = []
previous = ''
longest = ''

lost = False

for i in range(n):

    word = a[i].lower()
    player = (i % p) + 1

    if len(word) < 3:
        print("Player", player, "loses at turn",
              i+1, ": TOO SHORT")
        lost = True
        break

    if i > 0 and word[0] != previous[-1]:
        print("Player", player, "loses at turn",
              i+1, ": WRONG START")
        lost = True
        break

    if word in used:
        print("Player", player, "loses at turn",
              i+1, ": REPEATED")
        lost = True
        break

    used.append(word)
    previous = word

    if len(word) > len(longest):
        longest = word

if not lost:
    print("No one lost. Longest word:", longest)