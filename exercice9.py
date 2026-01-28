# TP 9 – Manipulation de données (CSV)


import csv

print("=== TP 9 - Manipulation de données CSV ===\n")

# 1. Créer un fichier CSV 
print("Création du fichier employes.csv...")
fichier = open("employes.csv", "w")
fichier.write("nom,departement,salaire\n")
fichier.write("KOUASSI Jean,Informatique,450000\n")
fichier.write("MENSAH Marie,Informatique,500000\n")
fichier.write("ADJOVI Paul,Comptabilite,350000\n")
fichier.write("KOFFI Sarah,Marketing,400000\n")
fichier.write("AGBO Thomas,Comptabilite,380000\n")
fichier.write("ASSOU Linda,Marketing,420000\n")
fichier.write("TOZO Marc,Informatique,550000\n")
fichier.close()
print("Fichier créé avec succès !\n")

# 2. Lire le fichier CSV
print("Lecture du fichier employes.csv...\n")
fichier = open("employes.csv", "r")
lecteur = csv.DictReader(fichier)

employes = []
for ligne in lecteur:
    employe = {
        "nom": ligne["nom"],
        "departement": ligne["departement"],
        "salaire": float(ligne["salaire"])
    }
    employes.append(employe)

fichier.close()

# Afficher tous les employés
print("Liste des employés :")
for employe in employes:
    print("-", employe["nom"], "-", employe["departement"], "-", employe["salaire"], "FCFA")
print()

#Calculer le salaire moyen par département
print("Calcul du salaire moyen par département...\n")

# Tous les départements
departements = []
for employe in employes:
    dept = employe["departement"]
    if dept not in departements:
        departements.append(dept)

#Moyenne pour chaque département
resultats = []
for dept in departements:
    total = 0
    nombre = 0
    
    for employe in employes:
        if employe["departement"] == dept:
            total = total + employe["salaire"]
            nombre = nombre + 1
    
    moyenne = total / nombre
    resultats.append({"departement": dept, "moyenne": moyenne, "nombre": nombre})

#Rapport textuel
print("RAPPORT SALARIAL PAR DÉPARTEMENT\n")
for resultat in resultats:
    print("Département :", resultat["departement"])
    print("Nombre d'employés :", resultat["nombre"])
    print("Salaire moyen :", resultat["moyenne"], "FCFA")
    print()

# Enregistrement du rapport dans un fichier
fichier = open("rapport_salaires.txt", "w")
fichier.write("RAPPORT SALARIAL PAR DÉPARTEMENT \n\n")
for resultat in resultats:
    fichier.write("Département : " + resultat["departement"] + "\n")
    fichier.write("Nombre d'employés : " + str(resultat["nombre"]) + "\n")
    fichier.write("Salaire moyen : " + str(resultat["moyenne"]) + " FCFA\n")
    fichier.write("\n")
fichier.close()

print("Rapport enregistré dans rapport_salaires.txt")