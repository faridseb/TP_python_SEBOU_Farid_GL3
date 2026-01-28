# TP 8 – Algorithmes et complexité
import time

print("=== TP 8 - Algorithmes et complexité ===\n")

# 1. Implémenter le tri à bulles
def tri_bulles(liste):
    n = len(liste)
    liste_copie = []
    for element in liste:
        liste_copie.append(element)

    for i in range(n):
        for j in range(0, n - i - 1):
            if liste_copie[j] > liste_copie[j + 1]:
                temp = liste_copie[j]
                liste_copie[j] = liste_copie[j + 1]
                liste_copie[j + 1] = temp
    
    return liste_copie

#la recherche linéaire
def recherche_lineaire(liste, valeur):
    for i in range(len(liste)):
        if liste[i] == valeur:
            return i
    return -1


print("Test du tri à bulles :")
liste_notes = [12, 8, 15, 10, 14, 9, 17, 11]
print("Liste originale :", liste_notes)
liste_triee = tri_bulles(liste_notes)
print("Liste triée :", liste_triee)
print()

print("Test de la recherche linéaire :")
valeur_cherchee = 15
position = recherche_lineaire(liste_notes, valeur_cherchee)
if position != -1:
    print("La valeur", valeur_cherchee, "est à la position", position)
else:
    print("La valeur", valeur_cherchee, "n'a pas été trouvée")
print()

#COMPARAISON DES PERFORMANCES
print("===== COMPARAISON DES PERFORMANCES =====\n")


grande_liste = []
for i in range(1000, 0, -1):
    grande_liste.append(i)

print("Test avec une liste de", len(grande_liste), "éléments\n")


debut = time.time()
resultat1 = tri_bulles(grande_liste)
fin = time.time()
temps_bulles = fin - debut
print("Tri à bulles - Temps :", temps_bulles, "secondes")


debut = time.time()
resultat2 = sorted(grande_liste)
fin = time.time()
temps_python = fin - debut
print("Tri Python - Temps :", temps_python, "secondes")

print("\nLe tri Python est", round(temps_bulles / temps_python, 2), "fois plus rapide")
print("\nConclusion : Les fonctions intégrées de Python sont optimisées !")
