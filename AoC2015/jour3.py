

with open("dataj3.txt", "r") as f:
    data = f.read()
    north = '^'
    south = 'v'
    east  = '>'
    west  = '<'

    actuel =''
    recent =''
    count = 0
    house = (0,0)
    listeHouse = []
    # x+1 = > ; x-1 = < ; y+1 = ^ ; y-1 = v
    for elm in data:

        if elm == north:
            house = (house[0], house[1]+1)
        elif elm == south:
            house = (house[0], house[1]-1)
        elif elm == east:
            house = (house[0]+1, house[1])
        elif elm == west:
            house = (house[0]-1, house[1])
        listeHouse.append(house)


    
    print(len(listeHouse))
    print(len(set(listeHouse)))