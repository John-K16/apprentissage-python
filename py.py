societe = "KMTA"
poste = input("Pour quel poste postulez-vous :")
nombre_postes = 4

nombre_candidats_retenus = 0
sont_retenus = []

while nombre_candidats_retenus < nombre_postes :
    nombre_candidats_retenus = nombre_candidats_retenus + 1
    

    nom = input("Nom du candidat :")
    sont_retenus.append(nom)


    print("---------------------------------------------------------------------------------------------------------------")
    for numero, nom in enumerate(sont_retenus, start=1):
    # on affiche la liste des candidats retenus.
     print(f"{numero}. {nom}")

    print("---------------------------------------------------------------------------------------------------------------")
