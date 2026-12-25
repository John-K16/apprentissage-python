nombre = int(input("Entrez un nombre :"))
combien = int(input("Combien de tours :"))
resultat = []
for i in range(1, combien + 1):
    total = nombre * i
    resultat.append(total)
    print(f"Lour {i} multiplier par {nombre} est : {total}")
print(f"VOICI MA LISTE {resultat}")