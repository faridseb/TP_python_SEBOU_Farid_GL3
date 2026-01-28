# TP 5 – Fichiers (lecture et écriture)


print(" TP 5 - Fichiers \n")

#Créer un fichier notes.txt contenant des notes
print("Création du fichier notes.txt")
fichier = open("notes.txt", "w")
fichier.write("12\n")
fichier.write("15\n")
fichier.write("10\n")
fichier.write("14\n")
fichier.write("13\n")
fichier.write("16\n")
fichier.write("11\n")
fichier.close()
print("Fichier créé avec succès !\n")

# Lisons le fichier et calculons la moyenne
print("Lecture du fichier notes.txt...")
fichier = open("notes.txt", "r")
lignes = fichier.readlines()
fichier.close()

notes = []
for ligne in lignes:
    note = float(ligne)
    notes.append(note)

print("Notes lues :", notes)

total = 0
for note in notes:
    total = total + note

moyenne = total / len(notes)
print("Moyenne calculée :", moyenne)

#résultat dans un fichier resultat.txt
print("\nÉcriture du résultat dans resultat.txt...")
fichier = open("resultat.txt", "w")
fichier.write("===== RÉSULTAT DES NOTES =====\n")
fichier.write("\n")
fichier.write("Nombre de notes : " + str(len(notes)) + "\n")
fichier.write("Notes : " + str(notes) + "\n")
fichier.write("Moyenne : " + str(moyenne) + "\n")
fichier.write("\n")

if moyenne >= 10:
    fichier.write("Résultat : ADMIS\n")
else:
    fichier.write("Résultat : AJOURNÉ\n")

fichier.close()
print("Résultat enregistré avec succès !")
print("\nVous pouvez consulter le fichier resultat.txt")