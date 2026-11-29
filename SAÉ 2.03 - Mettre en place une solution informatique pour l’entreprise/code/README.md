# Drive de supermarché - Version commandes

Cette version permet de créer, consulter, modifier et supprimer des commandes, d’ajouter des produits avec leurs quantités et d’afficher le total.

## Lancer le projet en local

Avec Python 3.12 ou 3.13, exécuter ces commandes depuis le dossier `code`.

```sh
python -m pip install -r requirements.txt
python manage.py makemigrations drive
python manage.py migrate
python peupler.py
python manage.py runserver
```

`peupler.py` remet les données à zéro et crée une commande d’exemple pour la démonstration. Ouvrir [la liste des commandes](http://127.0.0.1:8000/drive/commandes/).
