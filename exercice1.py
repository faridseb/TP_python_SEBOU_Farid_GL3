# TP 1 – Prise en main et structures de base

print(" TP 1 - Prise en main \n")

# le nom et l'âge de l'utilisateur
nom = input("Entrez votre nom : ")
age = int (input("Entrez votre âge : "))


if age >= 18:
    print("Vous êtes majeur.")
else:
    print("Vous êtes mineur.")

# les nombres pairs entre 1 et 100
print("\nLes nombres pairs entre 1 et 100 sont :")
for nombre in range(1, 101):
    if nombre % 2 == 0:
        print(nombre," \n")


print("merci anitchennnnnn")