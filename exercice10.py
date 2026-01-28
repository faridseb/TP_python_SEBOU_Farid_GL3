# TP 10 – Mini-projet de synthèse


import csv

print("=" * 50)
print("     SYSTÈME DE GESTION DES ÉTUDIANTS")
print("=" * 50)
print()

# Classe Etudiant
class Etudiant:
    def __init__(self, nom, matricule, age, notes):
        self.nom = nom
        self.matricule = matricule
        self.age = age
        self.notes = notes
    
    def calculer_moyenne(self):
        if len(self.notes) == 0:
            return 0
        total = 0
        for note in self.notes:
            total = total + note
        return total / len(self.notes)
    
    def obtenir_mention(self):
        moyenne = self.calculer_moyenne()
        if moyenne < 10:
            return "Ajourné"
        elif moyenne < 12:
            return "Passable"
        elif moyenne < 14:
            return "Bien"
        else:
            return "Très bien"
    
    def afficher(self):
        print("Nom :", self.nom)
        print("Matricule :", self.matricule)
        print("Âge :", self.age, "ans")
        print("Notes :", self.notes)
        print("Moyenne :", self.calculer_moyenne())
        print("Mention :", self.obtenir_mention())
        print()


# Classe pour gérer la liste des étudiants
class GestionEtudiants:
    def __init__(self):
        self.etudiants = []
    
    def ajouter_etudiant(self, etudiant):
        self.etudiants.append(etudiant)
    
    def afficher_tous(self):
        if len(self.etudiants) == 0:
            print("Aucun étudiant enregistré.\n")
            return
        
        print("\n===== LISTE DES ÉTUDIANTS =====\n")
        for etudiant in self.etudiants:
            etudiant.afficher()
    
    def afficher_admis(self):
        print("\n===== ÉTUDIANTS ADMIS =====\n")
        nombre_admis = 0
        for etudiant in self.etudiants:
            if etudiant.calculer_moyenne() >= 10:
                etudiant.afficher()
                nombre_admis = nombre_admis + 1
        
        if nombre_admis == 0:
            print("Aucun étudiant admis.\n")
    
    def calculer_statistiques(self):
        if len(self.etudiants) == 0:
            print("Aucune statistique disponible.\n")
            return
        
        total = 0
        meilleure = 0
        moins_bonne = 20
        
        for etudiant in self.etudiants:
            moy = etudiant.calculer_moyenne()
            total = total + moy
            if moy > meilleure:
                meilleure = moy
            if moy < moins_bonne:
                moins_bonne = moy
        
        moyenne_classe = total / len(self.etudiants)
        
        print("\n===== STATISTIQUES =====")
        print("Nombre total d'étudiants :", len(self.etudiants))
        print("Moyenne de la classe :", moyenne_classe)
        print("Meilleure moyenne :", meilleure)
        print("Moins bonne moyenne :", moins_bonne)
        print()
    
    def sauvegarder_fichier(self, nom_fichier):
        fichier = open(nom_fichier, "w")
        fichier.write("nom,matricule,age,notes,moyenne,mention\n")
        
        for etudiant in self.etudiants:
            notes_str = ""
            for note in etudiant.notes:
                notes_str = notes_str + str(note) + ";"
            notes_str = notes_str[:-1]  # Enlever le dernier ;
            
            ligne = etudiant.nom + ","
            ligne = ligne + etudiant.matricule + ","
            ligne = ligne + str(etudiant.age) + ","
            ligne = ligne + notes_str + ","
            ligne = ligne + str(etudiant.calculer_moyenne()) + ","
            ligne = ligne + etudiant.obtenir_mention() + "\n"
            
            fichier.write(ligne)
        
        fichier.close()
        print("Données sauvegardées dans", nom_fichier, "\n")
    
    def charger_fichier(self, nom_fichier):
        try:
            fichier = open(nom_fichier, "r")
            lignes = fichier.readlines()
            fichier.close()
            
            # Sauter la première ligne (en-tête)
            for i in range(1, len(lignes)):
                ligne = lignes[i].strip()
                parties = ligne.split(",")
                
                nom = parties[0]
                matricule = parties[1]
                age = int(parties[2])
                
                # Traiter les notes
                notes_str = parties[3].split(";")
                notes = []
                for note_str in notes_str:
                    notes.append(float(note_str))
                
                etudiant = Etudiant(nom, matricule, age, notes)
                self.ajouter_etudiant(etudiant)
            
            print("Données chargées depuis", nom_fichier, "\n")
        except:
            print("Fichier non trouvé ou erreur de lecture.\n")


# Programme principal
gestion = GestionEtudiants()

# Ajouter quelques étudiants
print("Ajout d'étudiants dans le système...\n")

etudiant1 = Etudiant("KOUASSI Jean", "L3-001", 20, [12, 14, 13, 15])
gestion.ajouter_etudiant(etudiant1)

etudiant2 = Etudiant("MENSAH Marie", "L3-002", 19, [16, 17, 15, 18])
gestion.ajouter_etudiant(etudiant2)

etudiant3 = Etudiant("ADJOVI Paul", "L3-003", 21, [8, 9, 7, 10])
gestion.ajouter_etudiant(etudiant3)

etudiant4 = Etudiant("KOFFI Sarah", "L3-004", 20, [14, 13, 15, 14])
gestion.ajouter_etudiant(etudiant4)

# Afficher tous les étudiants
gestion.afficher_tous()

# Afficher les étudiants admis
gestion.afficher_admis()

# Calculer les statistiques
gestion.calculer_statistiques()

# Sauvegarder dans un fichier
gestion.sauvegarder_fichier("etudiants.csv")

print("=" * 50)
print("  Programme terminé avec succès !")
print("=" * 50)
