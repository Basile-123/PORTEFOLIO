from django.db import models


# ===========================================================================
#  RAPPEL : Categorie, Produit et Client sont créés par tes coéquipiers.
#  On les redonne ici de façon MINIMALE pour que tes ForeignKey fonctionnent.
#  >>> Si Basile / Aymen ont déjà défini ces classes, NE LES RECOPIE PAS :
#      garde uniquement Commande et LigneProduit ci-dessous. <<<
# ===========================================================================

class Categorie(models.Model):
    nom = models.CharField(max_length=100, blank=False)
    descriptif = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.nom


class Produit(models.Model):
    nom = models.CharField(max_length=100, blank=False)
    date_peremption = models.DateField(blank=True, null=True)
    photo = models.ImageField(upload_to='produits/', blank=True, null=True)
    marque = models.CharField(max_length=100, blank=True)
    prix = models.DecimalField(max_digits=8, decimal_places=2, blank=False)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nom} ({self.prix} €)"


class Client(models.Model):
    nom = models.CharField(max_length=100, blank=False)
    prenom = models.CharField(max_length=100, blank=False)
    date_inscription = models.DateField(blank=True, null=True)
    adresse = models.TextField(blank=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"


# ===========================================================================
#  TA PARTIE  ->  tâche 5 (modèles) + tâches 11 / 13 (CRUD + quantités)
# ===========================================================================

class Commande(models.Model):
    """Une commande passée par un client sur le Drive."""
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    date = models.DateField(blank=False, null=False)

    def make_dico(self):
        # Permet de pré-remplir le formulaire lors d'une modification (cf. mémento §UPDATE)
        return {"client": self.client_id, "date": self.date}

    def cout_total(self):
        """Coût total de la commande = somme (prix produit x quantité) de chaque ligne."""
        total = 0
        for ligne in self.ligneproduit_set.all():
            total += ligne.sous_total()
        return total

    def __str__(self):
        return f"Commande n°{self.id} - {self.client} - {self.date}"


class LigneProduit(models.Model):
    """Un produit présent dans une commande, avec sa quantité (tâche 13)."""
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.IntegerField(blank=False, null=False, default=1)

    def make_dico(self):
        return {"commande": self.commande_id,
                "produit": self.produit_id,
                "quantite": self.quantite}

    def sous_total(self):
        return self.produit.prix * self.quantite

    def __str__(self):
        return f"{self.quantite} x {self.produit.nom}"
