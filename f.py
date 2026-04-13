# kind of an array problem?

# timeline
# BG | 0 | AG
# 0 AG = 0
# reincarnation happens immediately

known_avatars = int(input())
avatars = {}

for i in range(0, known_avatars):
    init = input().split(",")
    birth = init[0]
    death = init[1]
    name = init[2]

    # handle birth
    tmp_birth = birth.split(" ")
    if (tmp_birth[1] == "BG"):
        birth = int(tmp_birth[0]) * -1
    else:
        birth = int(tmp_birth[0])

    # handle death
    tmp_death = death.split(" ")
    if (tmp_death[1] == "BG"):
        death = int(tmp_death[0]) * -1
    else:
        death = int(tmp_death[0])
    
    avatars[name] = [birth,death,tmp_birth[1],tmp_death[1]]

# blank
input()

mythical = input().split(",")
birth = mythical[0]
death = mythical[1]
name = mythical[2]

# handle birth
tmp_birth = birth.split(" ")
if (tmp_birth[1] == "BG"):
    birth = int(tmp_birth[0]) * -1
else:
    birth = int(tmp_birth[0])

# handle death
tmp_death = death.split(" ")
if (tmp_death[1] == "BG"):
    death = int(tmp_death[0]) * -1
else:
    death = int(tmp_death[0])

overlaps = 0

for avatar in avatars.keys():
    cur_avatar = avatars[avatar]
    cur_birth = cur_avatar[0]
    cur_death = cur_avatar[1]

    birth_overlap, death_overlap = False, False

    if (cur_avatar[2] == "BG"):
        birth_overlap = not (birth < cur_death)
    else:
        birth_overlap = not (birth > cur_death)

    if (cur_avatar[3] == "BG"):
        death_overlap = not (death > cur_birth)
    else:
        death_overlap = not (death < cur_birth)

    print(birth_overlap, death_overlap, avatar)
    
    if (birth_overlap or death_overlap):
        print("Overlap: " + avatar)
        overlaps += 1

if (overlaps == 0):
    print("No overlap")
