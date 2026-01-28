# Travaux Pratiques Python - Licence 3

**Date :** Mercredi 28 janvier 2026  
**Enseignant :** Ing GBADAMASSI ABDOU-AKIM  
**Module :** Python - Niveau Licence 3

---

## Description

Ce dépôt contient les 10 travaux pratiques de Python réalisés dans le cadre du module de programmation Python en Licence 3. Chaque exercice couvre un aspect fondamental du langage Python et illustre des cas d'usage réels.

---

## Structure du Projet

```
TP_PYTHON/
│
├── exercice1.py    # Structures de base (variables, conditions, boucles)
├── exercice2.py    # Fonctions et modularité
├── exercice3.py    # Listes, tuples et dictionnaires
├── exercice4.py    # Manipulation de chaînes de caractères
├── exercice5.py    # Fichiers (lecture et écriture)
├── exercice6.py    # Gestion des exceptions
├── exercice7.py    # Programmation Orientée Objet (POO)
├── exercice8.py    # Algorithmes et complexité
├── exercice9.py    # Manipulation de données (CSV)
├── exercice10.py   # Mini-projet de synthèse
└── README.md       # Ce fichier
```

---

## Objectifs Pédagogiques

- Maîtriser les structures de base du Python
- Comprendre la programmation fonctionnelle
- Manipuler les structures de données
- Gérer les fichiers et la persistance des données
- Implémenter la Programmation Orientée Objet
- Analyser et optimiser des algorithmes
- Traiter des données au format CSV

---

## Description des Exercices

### TP 1 - Prise en main et structures de base
**Contexte :** Service de scolarité  
**Compétences :** Variables, conditions, boucles for  
**Contenu :**
- Saisie et affichage du nom et de l'âge
- Détermination majorité/minorité
- Affichage des nombres pairs de 1 à 100

### TP 2 - Fonctions et modularité
**Contexte :** Calcul automatique des moyennes  
**Compétences :** Définition de fonctions, paramètres, valeurs de retour  
**Contenu :**
- Fonction `calcul_moyenne()`
- Fonction `mention()` (Ajourné, Passable, Bien, Très bien)
- Tests avec plusieurs listes de notes

### TP 3 - Listes, tuples et dictionnaires
**Contexte :** Gestion des résultats académiques  
**Compétences :** Structures de données, parcours de collections  
**Contenu :**
- Stockage des étudiants avec dictionnaires
- Filtrage des étudiants admis (moyenne ≥ 10)
- Calcul de la moyenne générale

### TP 4 - Manipulation de chaînes
**Contexte :** Analyse de commentaires  
**Compétences :** Méthodes sur les chaînes, découpage et analyse  
**Contenu :**
- Comptage de mots
- Recherche du mot le plus long
- Vérification de palindrome

### TP 5 - Fichiers
**Contexte :** Sauvegarde de données scolaires  
**Compétences :** Lecture/écriture de fichiers  
**Contenu :**
- Création de `notes.txt`
- Lecture et calcul de moyenne
- Écriture du résultat dans `resultat.txt`

### TP 6 - Gestion des exceptions
**Contexte :** Sécurisation d'application  
**Compétences :** try/except/finally  
**Contenu :**
- Programme de division sécurisé
- Gestion division par zéro
- Gestion des saisies invalides

### TP 7 - Programmation Orientée Objet
**Contexte :** Système de gestion des étudiants  
**Compétences :** Classes, objets, méthodes  
**Contenu :**
- Classe `Etudiant` avec attributs et méthodes
- Calcul de moyenne
- Affichage des informations

### TP 8 - Algorithmes et complexité
**Contexte :** Optimisation de programmes  
**Compétences :** Algorithmes, analyse de complexité  
**Contenu :**
- Implémentation du tri à bulles
- Recherche linéaire
- Comparaison avec les fonctions Python natives

### TP 9 - Manipulation CSV
**Contexte :** Analyse de données RH  
**Compétences :** Module csv, traitement de données  
**Contenu :**
- Lecture d'un fichier CSV d'employés
- Calcul du salaire moyen par département
- Génération de rapport

### TP 10 - Mini-projet de synthèse
**Contexte :** Application complète de gestion  
**Compétences :** Intégration de tous les acquis  
**Contenu :**
- Application de gestion d'étudiants
- POO avec 2 classes
- Sauvegarde/chargement de données
- Statistiques complètes

---

## Comment Utiliser

### Prérequis
- Python 3.x installé sur votre machine
- Un terminal ou IDE Python (VS Code, PyCharm, etc.)

### Exécution

Pour exécuter un exercice spécifique :

```bash
python exercice1.py
```

Ou pour l'exercice 10 (mini-projet) :

```bash
python exercice10.py
```

---

## Concepts Python Couverts

- Variables et types de données
- Structures conditionnelles (if/else)
- Boucles (for, while)
- Fonctions et modularité
- Listes et dictionnaires
- Manipulation de chaînes
- Lecture/Écriture de fichiers
- Gestion des exceptions
- Programmation Orientée Objet
- Algorithmes de base
- Module CSV
- Statistiques et calculs

---

## Exemples de Sortie

### Exercice 1 - Exemple
```
Entrez votre nom : Jean
Entrez votre âge : 20
Vous êtes majeur.

Les nombres pairs entre 1 et 100 sont :
2 4 6 8 10 ... 100
```

### Exercice 10 - Exemple
```
==================================================
     SYSTÈME DE GESTION DES ÉTUDIANTS
==================================================

===== LISTE DES ÉTUDIANTS =====

Nom : KOUASSI Jean
Matricule : L3-001
Âge : 20 ans
Notes : [12, 14, 13, 15]
Moyenne : 13.5
Mention : Bien
```

---

## Technologies Utilisées

- **Python 3.x**
- **Module csv** (pour l'exercice 9)
- **Module time** (pour l'exercice 8)

---

## Remarques Importantes

- Le code utilise des méthodes **basiques** et simples, adaptées aux débutants
- Chaque fichier est **autonome** et peut être exécuté indépendamment
- Les commentaires expliquent les différentes étapes
- L'exercice 10 intègre plusieurs concepts des exercices précédents

---

## Auteur

**Étudiant en Licence 3**  
Cours de Python - ESA AGOE

---

## Contact Enseignant

**Ing GBADAMASSI ABDOU-AKIM**  
- Email : gbadamassia@gmail.com | developpe@fit-entreprise.com
- Fonction : Senior Software Engineer | Consultant informatique CCI TOGO
- Site : https://ingenieur-gbadamassi.com

---

## Remerciements

Merci à l'enseignant pour la qualité du cours et les exercices pratiques qui permettent de développer une vraie logique de programmation.

> *"Il faut travailler avec sagesse et vous êtes les responsables de votre vie"* - Ing. GBADAMASSI

---

## Date de Réalisation

**28 janvier 2026**  
Rendu avant 18h50
