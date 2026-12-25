while True:
    nombre = input("Entrez un nombre (ou tapez STOP pour arreter) :")
    e = "STOP"
    if nombre == e:
        break
    nombre = int(nombre)
    combien = int(input("Combien de tours:"))
    tour = 0 
    resultat = []
    while tour < combien:
        tour+=1
        total = tour * nombre
        resultat.append(total)
        print(f"Le tour {tour} multiplier par {nombre} est {total}")
    print(f"LA LISTE {resultat}")
    print("--------------------------------------------------------------------------")