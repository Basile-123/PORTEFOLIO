"""
Script de pré-remplissage de la base (à lancer une seule fois).
Terminal PyCharm :  python peupler.py
Crée quelques catégories, produits, clients et une commande d'exemple.
"""
import os, django, datetime
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "projet.settings")
django.setup()

from drive.models import Categorie, Produit, Client, Commande, LigneProduit

# On vide pour repartir propre
LigneProduit.objects.all().delete()
Commande.objects.all().delete()
Produit.objects.all().delete()
Categorie.objects.all().delete()
Client.objects.all().delete()

# Catégories
fruits = Categorie.objects.create(nom="Fruits & Légumes", descriptif="Produits frais")
epicerie = Categorie.objects.create(nom="Épicerie", descriptif="Produits secs")
boissons = Categorie.objects.create(nom="Boissons", descriptif="Boissons diverses")

# Produits
p1 = Produit.objects.create(nom="Pommes (1kg)", marque="Bio", prix=2.50, categorie=fruits)
p2 = Produit.objects.create(nom="Pâtes (500g)", marque="Barilla", prix=1.20, categorie=epicerie)
p3 = Produit.objects.create(nom="Jus d'orange (1L)", marque="Tropicana", prix=2.80, categorie=boissons)
p4 = Produit.objects.create(nom="Riz (1kg)", marque="Uncle Ben's", prix=3.10, categorie=epicerie)

# Clients
c1 = Client.objects.create(nom="Dupont", prenom="Marie",
                           date_inscription=datetime.date(2025, 1, 15),
                           adresse="12 rue des Lilas, Mulhouse")
c2 = Client.objects.create(nom="Martin", prenom="Paul",
                           date_inscription=datetime.date(2025, 3, 2),
                           adresse="5 avenue de Colmar, Mulhouse")

# Une commande d'exemple avec des lignes
cmd = Commande.objects.create(client=c1, date=datetime.date(2026, 6, 5))
LigneProduit.objects.create(commande=cmd, produit=p1, quantite=3)
LigneProduit.objects.create(commande=cmd, produit=p2, quantite=2)
LigneProduit.objects.create(commande=cmd, produit=p3, quantite=1)

print("Base peuplée avec succès !")
print(f"Commande n°{cmd.id} - coût total = {cmd.cout_total()} €")
