




roteur = 50
roteurOnZeroTimes = 0
roteurWasZeroLately = 0
def increaseOrDecreaseRoteur(Direction):
    global roteur
    global roteurOnZeroTimes
    global roteurWasZeroLately
    
    if Direction == "R": 
        fois = 0
        while roteur > 99:
            roteur = (roteur-100)  
            fois +=1
        if roteur != 0:
            roteurOnZeroTimes +=fois - roteurWasZeroLately
            
    elif Direction == "L":
        fois = 0
        while roteur < 0:
            roteur = (100+roteur)
            fois +=1
        if roteur != 0:
            roteurOnZeroTimes +=fois - roteurWasZeroLately 
           
def makeRotateRoteur(Direction, distance):
    global roteur
    global roteurOnZeroTimes
    global roteurWasZeroLately
    roteurWasZeroLately = 0
    
    if roteur == 0:
        roteurWasZeroLately = 1
        #print(f"roteur was zero lately : {roteurWasZeroLately}")


    if Direction == "R":
        roteur += distance
        if roteur > 99:
            increaseOrDecreaseRoteur("R")
    elif Direction == "L":
        roteur -= distance
        if roteur < 0:
            increaseOrDecreaseRoteur("L")

    if roteur == 0:
            roteurOnZeroTimes +=1  

    #print(f"{Direction} : {distance} === {roteur}") 
    return None

roteur = 50
roteurOnZeroTimes = 0

with open("dataj1.txt") as file:
    for line in file:
        direction = line[0]
        distance = int(line[1:].strip())

        if direction == "R":
            # Multiples de 100 strictement après l'ancien point
            roteurOnZeroTimes += (
                (roteur + distance) // 100
                - roteur // 100
            )
            roteur = (roteur + distance) % 100

        elif direction == "L":
            # Multiples de 100 rencontrés en tournant vers la gauche
            roteurOnZeroTimes += (
                (roteur - 1) // 100
                - (roteur - distance - 1) // 100
            )
            roteur = (roteur - distance) % 100

print(f"nim turn : {roteurOnZeroTimes}")
   
   