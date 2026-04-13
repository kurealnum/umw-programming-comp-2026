initial = input().split(" ")
W = int(initial[0])
I = int(initial[1])

# still strings
weight = input().split(" ")
intweights = []

for i in range(0, I):
    intweights.append(int(weight[i]))

intweights = sorted(intweights)
total = 0
total_weight = 0

for i in range(0, I):
    if (intweights[i] + total_weight > W):
        print(total)
        break

    total += 1
    total_weight += intweights[i]

if (total == I):
    print(total)
