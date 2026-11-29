from django.shortcuts import render, HttpResponseRedirect
from . import models
from .forms import CommandeForm, LigneProduitForm


# ===========================================================================
#  CRUD COMMANDE  (tâche 11)
# ===========================================================================

# --- READ ALL : afficher toutes les commandes -----------------------------
def afficher_commandes(request):
    liste = list(models.Commande.objects.all())
    return render(request, "drive/commandes_all.html", {"liste": liste})


# --- CREATE 1/2 : afficher le formulaire vide ------------------------------
def commande_formulaire(request):
    formulaire_vide = CommandeForm()
    return render(request, "drive/commande_formulaire.html",
                  {"formulaire": formulaire_vide})


# --- CREATE 2/2 : traiter les données du formulaire ------------------------
def commande_traitement(request):
    formulaire_plein = CommandeForm(request.POST)
    if formulaire_plein.is_valid():
        formulaire_plein.save()
        return HttpResponseRedirect("/drive/commandes/")
    else:
        return render(request, "drive/commande_formulaire.html",
                      {"formulaire": formulaire_plein})


# --- READ ONE : afficher la fiche détaillée d'une commande -----------------
#     (liste des produits + sous-totaux + coût total)
def commande_afficher_one(request, id):
    commande = models.Commande.objects.get(pk=id)
    lignes = list(commande.ligneproduit_set.all())
    return render(request, "drive/commande_detail.html",
                  {"commande": commande, "lignes": lignes})


# --- UPDATE 1/2 : pré-remplir le formulaire avec la commande existante -----
def commande_modifier(request, id):
    data = models.Commande.objects.get(pk=id)
    formulaire_avant_modif = CommandeForm(instance=data)
    return render(request, "drive/commande_formulaire.html",
                  {"formulaire": formulaire_avant_modif, "id": id})


# --- UPDATE 2/2 : sauvegarder la modification ------------------------------
def commande_sauvegarder_modif(request, id):
    data = models.Commande.objects.get(pk=id)
    formulaire_avec_modif = CommandeForm(request.POST, instance=data)
    if formulaire_avec_modif.is_valid():
        formulaire_avec_modif.save()
        return HttpResponseRedirect("/drive/commandes/")
    else:
        return render(request, "drive/commande_formulaire.html",
                      {"formulaire": formulaire_avec_modif, "id": id})


# --- DELETE : supprimer une commande ---------------------------------------
def commande_supprimer(request, id):
    data = models.Commande.objects.get(pk=id)
    data.delete()
    return HttpResponseRedirect("/drive/commandes/")


# ===========================================================================
#  GESTION DES LIGNES DE PRODUITS / QUANTITÉS  (tâche 13)
#  -> ajout / suppression de produits À L'INTÉRIEUR d'une commande
# ===========================================================================

# --- CREATE 1/2 : formulaire d'ajout d'une ligne pré-rattachée à la commande
def ligne_formulaire(request, id_commande):
    commande = models.Commande.objects.get(pk=id_commande)
    formulaire_vide = LigneProduitForm(initial={"commande": commande})
    return render(request, "drive/ligne_formulaire.html",
                  {"formulaire": formulaire_vide, "commande": commande})


# --- CREATE 2/2 : traiter l'ajout de la ligne ------------------------------
def ligne_traitement(request, id_commande):
    formulaire_plein = LigneProduitForm(request.POST)
    if formulaire_plein.is_valid():
        formulaire_plein.save()
        return HttpResponseRedirect("/drive/commande/" + str(id_commande) + "/")
    else:
        commande = models.Commande.objects.get(pk=id_commande)
        return render(request, "drive/ligne_formulaire.html",
                      {"formulaire": formulaire_plein, "commande": commande})


# --- DELETE : retirer une ligne (un produit) d'une commande ----------------
def ligne_supprimer(request, id):
    ligne = models.LigneProduit.objects.get(pk=id)
    id_commande = ligne.commande_id
    ligne.delete()
    return HttpResponseRedirect("/drive/commande/" + str(id_commande) + "/")
