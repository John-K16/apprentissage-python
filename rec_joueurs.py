nom_club = "FC KAARIS MENDE"

pays_requis = ["RDC", "RD.CONGO", "REPUBLIQUE DEMOCRATIQUE DU CONGO", "DRC"]
ville_requise = "KINSHASA"

nombre_candidats = 0
nombre_a_recruter = 4
sont_retenus = []

while len(sont_retenus) < nombre_a_recruter:

    print(f"\n--- CANDIDAT NUMERO {nombre_candidats + 1} ---")

    nom_candidat_joueur = input("Nom du candidat : ")
    taille = float(input("Taille du candidat : "))
    age = int(input("Age du candidat : "))
    pays = input("Pays d'origine du candidat : ").strip().upper()
    ville = input("Ville du candidat : ").strip().upper()

    if taille >= 1.80 and 18 <= age <= 25 and pays in pays_requis and ville == ville_requise:

        print(f"\nLe club {nom_club} souhaite la bienvenue aux nouveaux joueurs !")

        sont_retenus.append(nom_candidat_joueur)
        print("---------------------------------------------------------------------------------------")

    else:
        print("\nDésolé, ce candidat ne remplit pas tous les critères de recrutement.")

    nombre_candidats += 1


print("\n===== LISTE DES JOUEURS RETENUS =====")

if sont_retenus:
    for numero, nom_candidat_joueur in enumerate(sont_retenus, start=1):
        print(f"{numero}. {nom_candidat_joueur}")
else:
    print("Aucun joueur n'a été retenu.")

print(f"\nNombre de candidats examinés : {nombre_candidats}")
print(f"Nombre de joueurs retenus : {len(sont_retenus)}")

print("------------------------------------------------------------------------------------------------")