# On garde tout : nom + universite + statut
tous_les_etudiants = []

while True:
    print(f"\n----NOUVEL ETUDIANT----")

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
    elif 61 <= credits <= 100:
        print("MENTION NON AUTORISEE")
    else:
        statut = "AJOURNE"

    print(f"\n{nom_etudiant} : {statut}")

    # On range l'etudiant avec son universite
    tous_les_etudiants.append((nom_etudiant, universite, promotion, statut))

# ===== AFFICHAGE PAR UNIVERSITE =====
print("\===== RESULTATS PAR UNIVERSITE =====")

# On recupere toutes les universites sans doublon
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