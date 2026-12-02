


import os

parcours = ""

with open("dataj2.txt", 'r') as file:
    data = file.read()
    parcours = data.strip()

# : roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv

base = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

#parcours = "groovyyoyo"
#reorganize the parcours to get le longest distance
base_with_high_value = {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

new_parcours = sorted(parcours, key=lambda x: base_with_high_value[x], reverse=True)

parcours = ''.join(new_parcours)

#os._exit(0)



position_absolue = base['r']
position_absolue = 0
total = 0
longueur_cycle = len(base)

for couleur in parcours:
    cible = base[couleur]

    distance = (cible - position_absolue % longueur_cycle) % longueur_cycle
    if distance == 0:
        distance = longueur_cycle
    #print(f"Couleur: {couleur}, Position absolue: {position_absolue}, Cible: {cible}, Distance: {distance}")
    position_absolue += distance
    total += distance

print(total)











""" 

# with open("dataj2.txt", 'r') as file:
    data = file.read()
    

    parcours = "obbvb"
    
    len_data = len(data)
    len_parcours = len(parcours)

    index_of_eacher_parcours_element_in_data = []
    index_of_eacher_parcours_element_in_data.append(0)
    j = 0
    sum_of_index_gap = 0

    #Based on data loop
    # for i in range(len_data):
    #     if parcours[0] == 'r' and i == 0:
    #         pass
    #     elif j < len_parcours and data[i] == parcours[j]:
    #         index_of_eacher_parcours_element_in_data.append(i)
    #         j += 1
    #based on parcours loop
    for j in range(len_parcours):
        
        
        
    sum_of_index_gap = 0
    for i in range(1, len(index_of_eacher_parcours_element_in_data)):
        sum_of_index_gap += index_of_eacher_parcours_element_in_data[i] - index_of_eacher_parcours_element_in_data[i-1]


    print(sum_of_index_gap)
    print(index_of_eacher_parcours_element_in_data)






#find the index of each element of parcours in data and sum the gap between each index

index_of_eacher_parcours_element_in_data = []
index_of_eacher_parcours_element_in_data.append(0)

index_last_found = 0
count_of_number_of_passed_elements = 0

for element in parcours:
    
    if element in base and base[element] > index_last_found and base[element] < len(base):
        # print(f"Found {element} at index {base[element]}")
        count_of_number_of_passed_elements += (base[element] - index_last_found)
        index_of_eacher_parcours_element_in_data.append(count_of_number_of_passed_elements)
        index_last_found = base[element]

    else:
        # print(f"Did not find {element} at index {base[element]}")
        count_of_number_of_passed_elements += (len(base) - index_last_found) + base[element]
        
        index_last_found = base[element]
        
        index_of_eacher_parcours_element_in_data.append(count_of_number_of_passed_elements)
        # print(f"New index of {element} is {count_of_number_of_passed_elements}")
        # print(f"New index_last_found is {index_last_found}")

        

sum_of_index_gap = 0
for i in range(1, len(index_of_eacher_parcours_element_in_data)):
    sum_of_index_gap += index_of_eacher_parcours_element_in_data[i] - index_of_eacher_parcours_element_in_data[i-1]



#print(index_of_eacher_parcours_element_in_data)
print(sum_of_index_gap) 3369
 """