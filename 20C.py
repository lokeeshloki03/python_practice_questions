n = int(input())

accounts = {}

for i in range(n):
    a = input().split()
    command = a[0]

    if command == "OPEN":
        name = a[1]
        amount = int(a[2])

        if name in accounts or amount < 500:
            print(name, "CANNOT OPEN")
        else:
            accounts[name] = amount
            print(name, "OPENED", amount)

    elif command == "DEPOSIT":
        name = a[1]
        amount = int(a[2])

        if name not in accounts:
            print(name, "NO ACCOUNT")
        else:
            accounts[name] += amount
            print(name, "BALANCE", accounts[name])

    elif command == "WITHDRAW":
        name = a[1]
        amount = int(a[2])

        if name not in accounts:
            print(name, "NO ACCOUNT")
        elif accounts[name] - amount < 500:
            print(name, "INSUFFICIENT")
        else:
            accounts[name] -= amount
            print(name, "BALANCE", accounts[name])

    elif command == "TRANSFER":
        sender = a[1]
        receiver = a[2]
        amount = int(a[3])

        if sender not in accounts:
            print(sender, "NO ACCOUNT")
        elif receiver not in accounts:
            print(receiver, "NO ACCOUNT")
        elif accounts[sender] - amount < 500:
            print(sender, "INSUFFICIENT")
        else:
            accounts[sender] -= amount
            accounts[receiver] += amount

            print(sender, "SENT", amount, "TO", receiver)

for name in sorted(accounts):
    print(name, accounts[name])