# SAÉ 1.05 - Traiter des données

[← Retour au portfolio](../README.md)

## Contexte et situation professionnelle

Avec Adil El-Boumakhloufi, j’ai travaillé sur un outil pour repérer les fichiers qui prennent le plus de place dans un dossier. L’utilisateur choisit le dossier, puis retrouve le classement et la répartition des tailles dans une fenêtre.

### Ma contribution

J’ai travaillé sur les scripts Python et PowerShell et sur l’affichage des résultats. C’était ma première interface graphique en Python. J’ai découvert comment faire passer des résultats d’un script de traitement à une interface organisée en onglets.

### Répartition du travail

Notre support de présentation explique le fonctionnement de l’outil. Le résultat du binôme réunit la sélection du dossier, son analyse, l’enregistrement des résultats et leur affichage. Pour le graphique et les onglets, nous avons utilisé des modules fournis avec la SAÉ.

## Apprentissages critiques ciblés

**Créer des outils et applications informatiques pour les R&T · BUT 1**

- **AC13.02**. *Lire, exécuter, corriger et modifier un programme*. J’ai travaillé avec plusieurs scripts et appris à relier l’affichage PyQt5 au traitement des fichiers. [Fiche nationale de la SAÉ, p. 72](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/r-seaux-et-t-l-communications-30876.pdf#page=72)
- **AC13.05**. *Choisir les mécanismes de gestion de données adaptés au développement de l’outil et argumenter ses choix*. Je peux expliquer le choix du JSON dans notre application. Il permet au script d’analyse et à l’interface de partager une liste de chemins et de tailles que Python peut lire directement. [Fiche nationale de la SAÉ, p. 72](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/r-seaux-et-t-l-communications-30876.pdf#page=72)

## Description réflexive de mon activité

Pour suivre le programme, je pars du fichier `resultats.json`. Le script d’analyse garde les fichiers de plus de **10 Mio**, les classe du plus gros au plus petit et en retient au maximum **100**. L’interface relit ensuite ce fichier et affiche les légendes par groupes de **25**. Ce découpage me donne une méthode de diagnostic. Si un fichier manque à l’écran, je peux d’abord vérifier s’il figure dans le JSON, puis chercher du côté du classement ou de l’affichage.
