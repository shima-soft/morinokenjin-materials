Q = int(input())

accounts = {}
next_id = 1

for _ in range(Q):
    s = input()

    if s not in accounts:
        accounts[s] = next_id
        next_id += 1

    print(accounts[s])
