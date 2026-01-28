# TP 2 – Fonctions et modularité

print("TP 2 - Fonctions et modularité\n")

#Fonction pour calculer la moyenne
def calcul_moyenne(liste_notes):
    total = 0
    for note in liste_notes:
        total = total + note
    moyenne = total / len(liste_notes)
    return moyenne

#Fonction pour déterminer la mention
def mention(moyenne):
    if moyenne < 10:
        return "Ajourné"
    elif moyenne < 12:
        return "Passable"
    elif moyenne < 16:
        return "Bien"
    else:
        return "Très bien"

#Tester avec plusieurs listes de notes
print(" listes de notes et des mentions :\n")


notes1 = [12, 14, 13, 15]
moy1 = calcul_moyenne(notes1)
print("Étudiant 1  Notes :", notes1)
print("Moyenne :", moy1)
print("Mention :", mention(moy1))
print()

notes2 = [8, 9, 7, 10]
moy2 = calcul_moyenne(notes2)
print("Étudiant 2  Notes :", notes2)
print("Moyenne :", moy2)
print("Mention :", mention(moy2))
print()

notes3 = [16, 17, 15, 18]
moy3 = calcul_moyenne(notes3)
print("Étudiant 3 Notes :", notes3)
print("Moyenne :", moy3)
print("Mention :", mention(moy3))
print()
