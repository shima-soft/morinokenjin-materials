S = input()
count = 0
for c in S:
    if c == "o":
        count += 1
if count % 2 == 1:
    print("odd")
else:
    print("even")
