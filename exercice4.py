# TP 4 – Manipulation de chaînes de caractères

print(" TP 4 - Manipulation de chaînes \n")

#Enregistrement de la phrase
phrase = input("Entrez une phrase : ")

#Nombre de mots
mots = phrase.split()
nombre_mots = len(mots)
print("\nNombre de mots :", nombre_mots)

#mot le plus long
mot_plus_long = ""
for mot in mots:
    if len(mot) > len(mot_plus_long):
        mot_plus_long = mot

print("Le mot le plus long est :", mot_plus_long)
print("Il contient", len(mot_plus_long), "caractères")

#la phrase est un palindrome ?
# Enlever les espaces et mettre en minuscule
phrase_sans_espace = ""
for caractere in phrase:
    if caractere != " ":
        phrase_sans_espace = phrase_sans_espace + caractere

phrase_sans_espace = phrase_sans_espace.lower()

# Inverser la phrase
phrase_inversee = ""
for i in range(len(phrase_sans_espace) - 1, -1, -1):
    phrase_inversee = phrase_inversee + phrase_sans_espace[i]

# Comparer
if phrase_sans_espace == phrase_inversee:
    print("Cette phrase est un palindrome !/n")
else:
    print("Cette phrase n'est pas un palindrome./n")


