nb_vehicules = 15
nb_courses_par_mois = 12
apport_par_vehicule_par_course = 300

vehicule = 0
total_flotte = 0
total_general = []

while vehicule < nb_vehicules :
    vehicule = vehicule + 1
    total = nb_courses_par_mois * apport_par_vehicule_par_course 
    total_flotte = total_flotte + total
    total_general.append(total_flotte)

# Tous les prints en dehors de la boucle avec tabulation en gauche    
print(f"le total est {total}")
print(f"Le total flotte est {total_flotte}")
print(f"Le total general {total_general}")
    

print("------------------------------------------------------------------------------------------------")


