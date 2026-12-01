



def haveReapateadSequence(chaine):
    old=""
    for now in chaine:
    return 0
    
def motif_repetitif_int(nombre):
    """
    Vérifie si un entier est composé de répétitions d'un motif de chiffres.
    Exemple: 1414, 232323, 88881111 -> True
    
    :param nombre: int - L'entier à analyser
    :return: bool - True si répétitif, False sinon
    """
    if not isinstance(nombre, int):
        raise TypeError("Le paramètre doit être un entier (int).")
    
    # Convertir en chaîne pour analyser les chiffres
    chaine = str(abs(nombre))  # abs() pour ignorer le signe
    
    if len(chaine) <= 1:
        return False  # Un seul chiffre ou vide n'est pas considéré comme motif
    
    # Tester toutes les longueurs possibles de motif
    for i in range(1, len(chaine)//2 + 1):
        motif = chaine[:i]
        if motif * (len(chaine) // i) == chaine:
            return True
    return False


# --- Tests ---
print(motif_repetitif_int(1414))       # True
print(motif_repetitif_int(232323))     # True
print(motif_repetitif_int(88881111))   # True
print(motif_repetitif_int(1234))       # False
print(motif_repetitif_int(1111))       # True
print(motif_repetitif_int(-1414))      # True (ignore le signe)

with open("dataj2.txt") as file:
    content = file.read()
    data = content.split(",")
    for element in data:
        firtNumber = int(element.split("-")[0])
        secondNumber = int(element.split("-")[1])
        for number in range(firtNumber, secondNumber+1):
            print(f"{number}")
            print(haveReapateadSequence(str(number)))
        


    