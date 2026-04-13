N = int(input())
res = 0

for i in range(0,N):
    inputted = input()

    if (inputted == "purchase"):
        res += 15
    elif (inputted == "smash!"):
        res -= int(res/2)

print(res)

