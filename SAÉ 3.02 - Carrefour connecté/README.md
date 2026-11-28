<div align="center">

# Simulateur de carrefour connecté

**SAÉ 3.02 · Commit & Push**  
**Basile JUNG · Martin LE LANNO**

Une maquette du carrefour **Poudrière / Riquewihr / Ingersheim, à Colmar**, pour étudier le passage d’un véhicule d’urgence avec et sans optimisation.

**Python 3 · PySide6 · SQLite · UDP / JSON · Debian 13**

[Installer le projet](installation/README.md) · [Télécharger les ZIP](#téléchargements) · [Consulter les UML](#nos-diagrammes-uml)

<img src="docs/images/vm-carrefour.png" alt="Illustration de la VM Carrefour" width="45%"> <img src="docs/images/vm-vehicule.png" alt="Illustration de la VM Véhicule" width="45%">

</div>

[← Retour au portfolio](../README.md)

## Contexte et situation professionnelle

Avec Martin Le Lanno, j’ai répondu à une mise en situation d’appel d’offres. Nous devions montrer comment des feux pourraient faciliter le passage d’une ambulance. Nous avons choisi le carrefour de la route d’Ingersheim, de la rue de Riquewihr et de la rue de la Poudrière à Colmar. La maquette compare un passage avec le cycle habituel et un passage avec une préparation des feux et du trafic. [Bilan du projet](https://github.com/mlelanno/SAE-R3.02/blob/6eb186ffe1df7ec5b13e4c59028529996d2fda73/Bilan_Projet%20LE%20LANNO%20JUNG.pdf#page=1)

### Ma contribution

J’ai relevé les besoins du client avec Martin pendant le QQOQCP, puis j’ai rédigé le contexte et la problématique et défini les critères de choix du carrefour. J’ai contacté la Ville de Colmar pour obtenir le plan DWG. J’ai proposé le SVG et préparé le plan en passant par le DXF, puis par Inkscape. J’ai tracé les trajectoires et travaillé sur l’extraction et la lecture de leurs coordonnées. J’ai conçu la logique de séparation entre `carrefour.db`, qui fournit la géométrie, et `resultats.db`, qui conserve les essais. J’ai participé à la définition de l’architecture client-serveur. J’ai aussi rédigé le premier compte rendu et réalisé la vidéo de démonstration.

### Répartition du travail

Martin a relevé les exigences du client, participé au QQOQCP, puis contribué aux règles des feux, au choix de Qt et à la préparation des tests. Il s’est surtout occupé du comportement des voitures, en particulier de leur arrêt au feu et de leur déplacement pour laisser passer l’ambulance. Le bilan lui attribue aussi le travail principal sur l’interface et la communication UDP. Il a rédigé le deuxième compte rendu.

Nous avons défini les règles de priorité, testé les échanges entre les deux VM et rédigé ensemble le bilan final, le guide et le README. Nous avons écrit de courts blocs de code pour préciser la logique, puis utilisé l’IA pour assembler et compléter le programme. Nous avons présenté la maquette ensemble. [Organisation du binôme dans le bilan](https://github.com/mlelanno/SAE-R3.02/blob/6eb186ffe1df7ec5b13e4c59028529996d2fda73/Bilan_Projet%20LE%20LANNO%20JUNG.pdf#page=3) · [IAgraphie](https://github.com/mlelanno/SAE-R3.02/blob/6eb186ffe1df7ec5b13e4c59028529996d2fda73/IAGraphie%20LE%20LANNO%20JUNG.pdf)

## Apprentissages critiques ciblés

**Créer des outils et applications informatiques pour les R&T · BUT 2**

- **AC23.03**. *Utiliser un protocole réseau pour programmer une application client/serveur*. J’ai participé à la définition du rôle de chaque machine. Dans notre version livrée, le client de la VM Véhicule envoie une demande `URGENCE` en JSON sur le port UDP 9999. La VM Carrefour traite la demande et renvoie un statut. [Fiche nationale de la SAÉ, p. 118](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/r-seaux-et-t-l-communications-30876.pdf#page=118) · [Envoi côté client](https://github.com/mlelanno/SAE-R3.02/blob/6eb186ffe1df7ec5b13e4c59028529996d2fda73/src/vehicule/client_urgence.py#L4-L22) · [Traitement côté carrefour](https://github.com/mlelanno/SAE-R3.02/blob/6eb186ffe1df7ec5b13e4c59028529996d2fda73/src/carrefour/simulation.py#L466-L478)
- **AC23.05**. *Accéder à un ensemble de données depuis une application et/ou un site web*. J’ai travaillé sur le passage des tracés SVG aux données SQLite. L’application relit les segments dans l’ordre pour dessiner les chemins. À la fin d’un essai, elle enregistre notamment la durée, le mode et les paramètres de simulation. [Fiche nationale de la SAÉ, p. 118](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/r-seaux-et-t-l-communications-30876.pdf#page=118) · [Chargement des trajets](https://github.com/mlelanno/SAE-R3.02/blob/6eb186ffe1df7ec5b13e4c59028529996d2fda73/src/carrefour/simulation.py#L65-L107) · [Écriture d’un essai](https://github.com/mlelanno/SAE-R3.02/blob/6eb186ffe1df7ec5b13e4c59028529996d2fda73/src/carrefour/simulation.py#L197-L215)

## Description réflexive de mon activité

Le plan de la Ville me donnait la forme du carrefour. Il me fallait aussi des chemins que Python puisse faire suivre aux voitures. Dans Inkscape, j’ai utilisé des couleurs pour distinguer les itinéraires, les arrêts, les entrées et les sorties. L’extracteur lit les tracés et SQLite conserve l’ordre de leurs segments. Au chargement, le simulateur contrôle la présence des douze trajectoires et vérifie que chacune commence par la commande `M`, qui fixe sa position de départ. Il reconstruit ensuite les lignes et les courbes dans Qt.

Je peux retrouver le trajet de l’ambulance dans la base. Le premier segment du **trajet 11** est une commande `M` au point **(816, 1096)** dans le repère du SVG. Ensuite, le programme lit les autres segments du même trajet dans l’ordre. J’ai retenu qu’un repère visuel simple peut servir de point de départ à un format de données que le programme peut contrôler. Pour une autre carte, je garderais la même structure de base et je referais les tracés. [Base des trajectoires](https://github.com/mlelanno/SAE-R3.02/blob/6eb186ffe1df7ec5b13e4c59028529996d2fda73/src/carrefour/carrefour.db) · [Reconstruction dans Qt](https://github.com/mlelanno/SAE-R3.02/blob/6eb186ffe1df7ec5b13e4c59028529996d2fda73/src/carrefour/simulation.py#L65-L107)

Le code et l’installation étaient prêts avant la remise du bilan et de l’IAgraphie. Les deux documents ont pris plus de temps que prévu. Sur un prochain projet, je commencerais à noter mes choix et les échanges avec l’IA pendant les essais pour pouvoir terminer ces documents en même temps que la maquette. [Calendrier dans le bilan](https://github.com/mlelanno/SAE-R3.02/blob/6eb186ffe1df7ec5b13e4c59028529996d2fda73/Bilan_Projet%20LE%20LANNO%20JUNG.pdf#page=4)

## Deux VM pour une démonstration

La **VM Carrefour** affiche le trafic, reçoit les demandes d’urgence et enregistre les temps de parcours. La **VM Véhicule** envoie la demande depuis un client Python indépendant.

**Sur Proxmox, la configuration réseau décrite pour VirtualBox n’est pas à faire.** Conserver le réseau déjà configuré sur les VM et suivre directement les étapes d’installation du projet dans la [notice](installation/README.md).

1. Ouvrir la simulation sur Carrefour et choisir le trafic ainsi que le mode.
2. Lancer le client sur Véhicule et saisir l’IP interne de Carrefour.
3. Observer le passage de l’ambulance, puis consulter le résultat enregistré dans SQLite.

Le changement de mode ne déclenche pas d’ambulance. L’urgence est demandée uniquement depuis le client. Le port UDP est fixé à **9999**.

<details>
<summary><strong>Voir un aperçu de la simulation</strong></summary>

![Aperçu de la simulation et de ses commandes](docs/images/simulation.png)

</details>

## Téléchargements

| Ressource | Contenu | Accès |
|---|---|---|
| **ZIP Carrefour** | Simulation, plan SVG, images, trajectoires SQLite et dépendances | [Télécharger](ZIP/VM_Carrefour.zip?raw=1) |
| **ZIP Véhicule** | Client d’urgence Python | [Télécharger](ZIP/VM_Vehicule.zip?raw=1) |
| **Notice en ligne** | Réseau, installation et lancement des deux VM | [Lire la notice](installation/README.md) |
| **Fiche PDF** | Support d’installation illustré | [Ouvrir le PDF](installation/Fiche_installation.pdf) |

Les OVA restent hébergés sur Google Drive et ne sont pas inclus dans ce dépôt. La fiche PDF est le support prévu pour leurs liens de téléchargement ; ces liens restent à y ajouter. L’installation à partir des deux ZIP est disponible dès maintenant.

## Ce que fait la maquette

- Affichage du carrefour SVG et animation de **12 trajectoires**.
- Trois niveaux de circulation : **faible, moyen et dense**.
- Gestion des feux, des files et des véhicules qui tournent à gauche.
- Comparaison d’un passage d’urgence **avec ou sans optimisation**.
- Réception UDP dans un **QThread**, avec des signaux Qt pour transmettre les demandes à l’interface.
- Chargement des trajectoires depuis **carrefour.db** et sauvegarde des essais dans **resultats.db**.

La liaison réseau représente le **V2I**, entre le véhicule et le carrefour. Les réactions des autres voitures représentent le principe du **V2V dans la simulation** : chaque voiture ne possède pas son propre client réseau. Le passage des trains et le panneau d’information dynamique ne sont pas simulés.

## Nos diagrammes UML

Ces deux schémas ont été **dessinés à la main par le binôme**. Les photographies sont conservées telles qu’elles ont été fournies.

### Diagramme de classes

![Diagramme de classes réalisé à la main](UML/classes.png)

[Ouvrir l’image en grand](UML/classes.png)

### Diagramme de déploiement

![Diagramme de déploiement des deux VM réalisé à la main](UML/deploiement.jpg)

[Ouvrir l’image en grand](UML/deploiement.jpg)

Les adresses écrites sur le schéma sont des **exemples de configuration**. Le client demande l’IP interne réellement attribuée à Carrefour. La version livrée utilise également `carrefour.db` pour les trajectoires, en plus de la base des résultats représentée sur le dessin.

## Organisation du dépôt

```text
.
├── README.md                      Présentation du projet
├── requirements.txt               Version exacte de PySide6
├── ZIP/
│   ├── VM_Carrefour.zip            Archive à installer sur Carrefour
│   └── VM_Vehicule.zip             Archive à installer sur Véhicule
├── UML/
│   ├── classes.png                Notre diagramme de classes
│   └── deploiement.jpg            Notre diagramme de déploiement
├── installation/
│   ├── README.md                  Notice d’installation en ligne
│   ├── Fiche_installation.pdf      Fiche illustrée
│   └── Fiche_installation.docx     Source modifiable de la fiche
├── src/
│   ├── carrefour/                 Fichiers du ZIP Carrefour
│   └── vehicule/                  Fichier du ZIP Véhicule
└── docs/images/                   Illustrations et aperçu
```

Les fichiers de `src/` sont identiques à ceux des deux ZIP. `resultats.db` est créé lors de l’utilisation et ignoré par Git pour conserver un dépôt sans essais personnels. La base `carrefour.db`, nécessaire au démarrage, est fournie.

## Remerciements

Merci aux services chargés de la topographie et de la voirie de la **Ville de Colmar** pour les plans transmis et leur aide dans la préparation de cette maquette.
