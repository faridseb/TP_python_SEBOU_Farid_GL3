# TP 3 – Listes, tuples et dictionnaires

print(" TP 3 - Listes, tuples et dictionnaires \n")

#liste d'étudiants 
etudiants = [
    {"nom": "KOUASSI Jean", "age": 20, "moyenne": 12.5},
    {"nom": "MENSAH Marie", "age": 19, "moyenne": 15.0},
    {"nom": "ADJOVI Paul", "age": 21, "moyenne": 8.5},
    {"nom": "KOFFI Sarah", "age": 20, "moyenne": 14.0},
    {"nom": "AGBO Thomas", "age": 22, "moyenne": 9.0}
]

#les étudiants admis
print("Liste des étudiants admis :\n")
for etudiant in etudiants:
    if etudiant["moyenne"] >= 10:
        print("Nom :", etudiant["nom"])
        print("Âge :", etudiant["age"], "ans")
        print("Moyenne :", etudiant["moyenne"])
        print()

# 3. Calculer la moyenne générale de la classe
total = 0
for etudiant in etudiants:
    total = total + etudiant["moyenne"]

moyenne_generale = total / len(etudiants)

print("STATISTIQUES DE LA CLASSE \n")
print("Nombre total d'étudiants :", len(etudiants))
print("Moyenne générale de la classe :", moyenne_generale)