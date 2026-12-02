from pathlib import Path

base = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
parcours = Path('dataj2.txt').read_text().strip()

position = 0
total = 0
for element in parcours:
    cible = base[element]
    distance = (cible - position % len(base)) % len(base)
    if distance == 0:
        distance = len(base)
    position += distance
    total += distance

print('longueur:', len(parcours))
print('total:', total)
print('position modulo:', position % len(base))
