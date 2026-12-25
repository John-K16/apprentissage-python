tous_les_etudiants = []

while True:
    print("\n----NOUVEL ETUDIANT----")
    universite = input("Entrer université (ou tapez STOP pour terminer) :").strip().upper()
    if universite == "STOP":
        break

    filiere = input("Entrer la filiere :")
    promotion = input("Entrer la promotion :")
    nom = input("Nom étudiant :")
    credits = int(input("Entrer le nombre de crédits :"))

    if credits == 60:
        statut = "PASSAGE AUTORISE"
        print(statut)
    elif 45 <= credits <= 59:
        statut = "PASSAGE AVEC DETTE"
        print(statut)
    else:
        statut = "AJOURNE"
        print(statut)

    tous_les_etudiants.append((nom, universite, filiere, promotion, credits, statut))

    

for numero, etudiant in enumerate(tous_les_etudiants, start=1):
    print(f"{numero}. {etudiant[0]} - {etudiant[1]} - {etudiant[2]} - {etudiant[3]} - {etudiant[4]} crédits - {etudiant[5]}")

liste_universites = []
for nom, universite, filiere, promotion, credits, statut in tous_les_etudiants:
    if universite not in liste_universites:
        liste_universites.append(universite)

print("\n====RESULTAT PAR UNIVERSITE====")

for universite in liste_universites:
    print(f"\n=== {universite} ===")
    for nom, uni, filiere, promotion, credits, statut in tous_les_etudiants:
        if uni == universite:
            print(f" - {nom} - {filiere} - {promotion} - {credits} crédits - {statut}")