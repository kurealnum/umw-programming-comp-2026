xy = input().split(" ")
aang_x = int(xy[0])
aang_y = int(xy[1])

xy = input().split(" ")
cm_x = int(xy[0])
cm_y = int(xy[1])

num_obs = int(input())
# [upper_left_x, upper_left_y, bottom_right_x, bottom_right_y]
rects = []

for i in range(0, num_obs):
    rect = input().split(" ")
    upper_left_x = int(rect[0])
    upper_left_y = int(rect[1])
    bottom_right_x = int(rect[2])
    bottom_right_y = int(rect[3])
    rects.append([upper_left_x, upper_left_y, bottom_right_x, bottom_right_y])

# scan squares from left to right
if (aang_x > cm_x):
    if (aang_y > cm_y):
        rects = sorted(rects, key=lambda rect: rect[0])
    else:
        rects = sorted(rects, key=lambda rect: rect[0])
# scan squares from right to left
else:
    if (aang_y > cm_y):
        rects = sorted(rects, key=lambda rect: rect[0], reverse=True)
    else:
        rects = sorted(rects, key=lambda rect: rect[0], reverse=True)


# calculate line
# y = mx + b
# y - y1 = m(x - x1)
# y = mx + (y1 + (m * x1))
def get_y(x):
    slope = (aang_y - cm_y)/(aang_x - cm_x)
    return slope * x + (cm_y - (slope * cm_x))

# does line go through any of the rects?
hit = False

for i, rect in enumerate(rects):
    upper_left_x = int(rect[0])
    upper_left_y = int(rect[1])
    bottom_right_x = int(rect[2])
    bottom_right_y = int(rect[3])

    if (aang_x == cm_x):
        # just check if we cross the y values
        hits_x = (aang_x < bottom_right_x) and (aang_x > upper_left_x)
        hits_y = ((cm_y > upper_left_y) and (aang_y < bottom_right_y)) or ((cm_y < bottom_right_y) and (aang_y > upper_left_y))
        if (hits_x and hits_y):
            hit = True
            print("Obstacle " + str(i + 1) + " hit")
            break

    elif ((get_y(upper_left_x) <= upper_left_y) and (get_y(bottom_right_x) >= bottom_right_y)):
        hit = True
        print("Obstacle " + str(i + 1) + " hit")
        break

if (not hit):
    print("Aang hit")
