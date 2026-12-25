tous_les_etudiants = []

while True:
    print("\n--- NOUVEL ETUDIANT ---")

    universite = input("Universite (ou tape STOP pour terminer) : ").strip().upper()
    if universite == "STOP":
        break

    filiere = input("Filiere : ")
    promotion = input("Promotion : ")
    nom_etudiant = input("Nom de l'Etudiant : ")
    credits = int(input("Credits obtenus : "))

    if credits == 60:
        statut = "PASSAGE AUTORISE"
    elif 45 <= credits <= 59:
        statut = "PASSAGE AVEC DETTE"
    else:
        statut = "AJOURNE"

    print(f"{nom_etudiant} : {statut}")

    tous_les_etudiants.append((nom_etudiant, universite, promotion, statut))

print("\n===== RESULTATS PAR UNIVERSITE =====")

liste_universites = []
for nom, univ, promo, statut in tous_les_etudiants:
    if univ not in liste_universites:
        liste_universites.append(univ)

for univ in liste_universites:
    print(f"\n--- UNIVERSITE : {univ} ---")
    numero = 1
    for nom, u, promo, statut in tous_les_etudiants:
        if u == univ:
            print(f"{numero}. {nom} - {promo} - {statut}")
            numero += 1

print(f"\nNombre total d'etudiants examines : {len(tous_les_etudiants)}")