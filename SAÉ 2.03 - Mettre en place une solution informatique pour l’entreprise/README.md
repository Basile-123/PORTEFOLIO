# SAÉ 2.03 - Mettre en place une solution informatique pour l’entreprise

[← Retour au portfolio](../README.md)

## Contexte et situation professionnelle

Avec Armin et Aymen, j’ai développé une application web de gestion d’un drive de supermarché en Django. Le personnel devait pouvoir gérer les catégories, les produits, les clients et les commandes depuis son navigateur.

### Ma contribution

J’ai réalisé les quatre actions de gestion des catégories. J’ai ajouté les vues pour afficher la liste, ajouter, modifier et supprimer une catégorie. J’ai relié les vues aux URL et préparé un tableau pour la liste et un formulaire partagé entre l’ajout et la modification. J’ai aussi travaillé sur la préparation de l’environnement avec une VM Django et une VM MariaDB. [Mon commit sur la gestion des catégories](https://github.com/Basile-123/SAE_Drive/commit/5c4a1a14a7fd83f9b596a426c75fe71c6c33db66)

### Répartition du travail

Dans notre planning, je prenais en charge les catégories, Armin les commandes, et Aymen les produits, les clients et les lignes de commande. L’historique montre aussi qu’Aymen a intégré les catégories et les commandes dans la branche commune. [Planning du groupe](https://github.com/Basile-123/SAE_Drive/blob/1be89c055e76472a7fa3085eb31c9e4597e654d9/Planning_Gantt_Sujet4_%28Basile_Armin_Aymen%29.xlsx) · [Fusion des fonctionnalités](https://github.com/Basile-123/SAE_Drive/commit/963295fa57ad0f18a369ae57842e16343d8d4766)

## Apprentissages critiques ciblés

**Créer des outils et applications informatiques pour les R&T · BUT 1**

- **AC13.04**. *Connaître l’architecture et les technologies d’un site Web*. J’ai relié une URL, une vue, un modèle et un gabarit HTML pour que l’utilisateur puisse modifier une catégorie depuis son navigateur. [Fiche nationale de la SAÉ, p. 95](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/r-seaux-et-t-l-communications-30876.pdf#page=95)

## Description réflexive de mon activité

J’ai utilisé le même formulaire pour ajouter et modifier une catégorie. Lors d’une modification, l’URL contient l’identifiant de la catégorie. La vue s’en sert pour retrouver l’enregistrement, remplir le formulaire puis enregistrer le nouveau nom et le nouveau descriptif. Je peux suivre une demande du navigateur jusqu’à la base en lisant ces fichiers dans cet ordre. [Routes des catégories](https://github.com/Basile-123/SAE_Drive/blob/1be89c055e76472a7fa3085eb31c9e4597e654d9/sae_project/urls.py#L21-L25) · [Vue et formulaire de modification](https://github.com/Basile-123/SAE_Drive/blob/1be89c055e76472a7fa3085eb31c9e4597e654d9/sae_app/views.py#L88-L95)

Pendant la préparation de MariaDB, j’ai rencontré l’erreur `Unknown database 'drive_db'`. J’ai compris que le connecteur Python permet à Django de parler à MariaDB et que la base doit exister avant de lancer les migrations. Si je retrouve cette erreur, je vérifierai l’existence de la base sur le serveur avant de toucher aux vues.
