# TP 6 – Gestion des exceptions


print(" TP 6 - Gestion des exceptions\n")


# Fonction de division avec gestion des erreurs
continuer = "oui"

while continuer == "oui":
    try:
        
        print("Entrez deux nombres pour effectuer une division :")
        nombre1 = input("Premier nombre : ")
        nombre2 = input("Deuxième nombre : ")
        
        nombre1 = float(nombre1)
        nombre2 = float(nombre2)
        
        resultat = nombre1 / nombre2
        
        print("\nRésultat :", nombre1, "/", nombre2, "=", resultat)
        print("Division effectuée avec succès !\n")
        
    except ZeroDivisionError:
        print("\n ERREUR : Division par zéro impossible !")
        print("Le deuxième nombre ne peut pas être zéro.\n")
        
    except ValueError:
        print("\n ERREUR : Saisie invalide !")
        print("Veuillez entrer uniquement des nombres.\n")
        
    except:
        print("\n ERREUR : Une erreur inattendue s'est produite.\n")
        
    finally:
        print("--- Fin de l'opération ---\n")
    
    # Demander si on continue
    continuer = input("Voulez-vous faire une autre division ? (oui/non) : ")
    continuer = continuer.lower()
    print()

print("Fin du programme !")
