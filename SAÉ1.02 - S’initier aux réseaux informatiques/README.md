# SAÉ 1.02 - S’initier aux réseaux informatiques

[← Retour au portfolio](../README.md)

## Contexte et situation professionnelle

En première année, j’ai configuré dans EVE-NG un réseau local avec un commutateur et un routeur. Il fallait séparer des postes en plusieurs groupes et rendre possible la communication entre leurs réseaux.

### Ma contribution

J’ai réparti les ports des postes entre les VLAN 10, 20, 30 et 40. J’ai configuré le port Ethernet33 du commutateur en trunk 802.1Q pour transporter les quatre VLAN. Côté routeur, j’ai associé chaque VLAN à une sous-interface et à une adresse de passerelle. Mes deux exports de configuration et l’archive EVE-NG sont dans le dossier.

## Apprentissages critiques ciblés

**Administrer les réseaux et l’Internet · BUT 1**

- **AC11.03**. *Configurer les fonctions de base du réseau local*. J’ai configuré les ports des postes, le trunk et les passerelles des quatre VLAN. [Fiche nationale de la SAÉ, p. 69](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/r-seaux-et-t-l-communications-30876.pdf#page=69)

## Description réflexive de mon activité

Pour expliquer ma configuration, je prends le VLAN 20. Un poste y entre par un port d’accès. Sur le lien vers le routeur, les trames de ce VLAN portent le numéro 20. Elles arrivent sur la sous-interface `Ethernet0/0.20`, qui porte l’adresse `172.20.75.30/27`. J’ai compris qu’en cas de problème je pouvais suivre ces trois points dans l’ordre. Je vérifierais d’abord le VLAN du port du poste, puis les VLAN autorisés sur le trunk, puis l’adresse et le masque de la passerelle.
