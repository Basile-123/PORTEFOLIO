# SAÉ 2.03 - Mettre en place une solution informatique pour l’entreprise

[← Retour au portfolio](../README.md)

## Contexte et situation professionnelle

Notre groupe a développé une application Django pour gérer les catégories, les produits, les clients et les commandes d’un drive de supermarché.

### Ma contribution

J’ai ajouté les pages pour afficher, créer, modifier et supprimer les catégories. J’ai relié les formulaires aux vues Django et participé à la préparation des deux VM pour l’application et la base MariaDB.

### Répartition du travail

- **Basile**. Gestion des catégories et préparation de l’application Django avec Armin.
- **Armin**. Modèles des commandes et gestion des commandes.
- **Aymen**. Schéma de la base, gestion des produits, des clients et des lignes de commande.

Armin et moi avons aussi travaillé sur l’interface et la gestion des quantités. [Planning du groupe](livrables/planning-gantt.xlsx)

## Apprentissages critiques ciblés

**Créer des outils et applications informatiques pour les R&T · BUT 1**

- **AC13.04**. *Connaître l’architecture et les technologies d’un site Web*. J’ai relié les URL, les vues Django et les pages HTML pour gérer les catégories depuis le navigateur. [Fiche nationale de la SAÉ, p. 95](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/r-seaux-et-t-l-communications-30876.pdf#page=95)

## Description réflexive de mon activité

J’ai gardé un seul formulaire pour l’ajout et la modification. Pour une modification, Django lit l’identifiant dans l’URL et ouvre le formulaire avec les valeurs déjà enregistrées. J’ai compris où chercher si une page affiche la mauvaise catégorie.

[Version commandes du ZIP](code/README.md) · [Projet complet sur GitHub](https://github.com/Basile-123/SAE_Drive)
