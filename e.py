# so this basically represents an entire recipe

# number of ingredients in stock
I = int(input())
ingredient_quantity = {}

for i in range(0, I):
    # assuming that it looks like this: "quantity name"
    init = input().split(" ")
    name = ""

    for string in init[1:len(init)]:
        name += string

    ingredient_quantity[name] = int(init[0])
    
# blank line
input()

# quantity of ingredient 
R = int(input())
ingreident_needed = {}

for i in range(0, R):
    # "num_of_ingredients name"
    init = input().split(" ")

    name = ""

    for string in init[1:len(init)]:
        name += string

    ingreident_needed[name] = int(init[0])

servings = 0

while True:
    should_continue = True
    for i in ingreident_needed.keys():
        if (not ingredient_quantity.get(i)):
            should_continue = False
            break

        cur_in_stock = ingredient_quantity[i]
        needed = ingreident_needed[i]

        if (int(cur_in_stock) - int(needed) < 0):
            should_continue = False
            break

        ingredient_quantity[i] -= ingreident_needed[i]
        
    if (not should_continue):
        break

    servings += 1

print(servings)
