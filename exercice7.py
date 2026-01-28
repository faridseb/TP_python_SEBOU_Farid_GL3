# TP 7 – Programmation Orientée Objet (POO)


print(" TP 7 - POO \n")

#Créer une classe Etudiant
class Etudiant:
    
    #Constructeur 
    def __init__(self, nom, matricule, notes):
        self.nom = nom
        self.matricule = matricule
        self.notes = notes
    
    
    def calculer_moyenne(self):
        total = 0
        for note in self.notes:
            total = total + note
        moyenne = total / len(self.notes)
        return moyenne
    
    
    def afficher_infos(self):
        print(" INFORMATIONS ÉTUDIANT ")
        print("Nom :", self.nom)
        print("Matricule :", self.matricule)
        print("Notes :", self.notes)
        moyenne = self.calculer_moyenne()
        print("Moyenne :", moyenne)
        
        if moyenne >= 10:
            print("Statut : ADMIS")
        else:
            print("Statut : AJOURNÉ")
        print()



print("AFFICHAGE :\n")

# Étudiant 1
etudiant1 = Etudiant("KOUASSI Jean", "L3-2024-001", [12, 14, 13, 15])
etudiant1.afficher_infos()

# Étudiant 2
etudiant2 = Etudiant("MENSAH Marie", "L3-2024-002", [16, 17, 15, 18])
etudiant2.afficher_infos()

# Étudiant 3
etudiant3 = Etudiant("ADJOVI Paul", "L3-2024-003", [8, 9, 7, 10])
etudiant3.afficher_infos()

# Comparaison des moyennes
print("COMPARAISON")
print(etudiant1.nom, "- Moyenne :", etudiant1.calculer_moyenne())
print(etudiant2.nom, "- Moyenne :", etudiant2.calculer_moyenne())
print(etudiant3.nom, "- Moyenne :", etudiant3.calculer_moyenne())
