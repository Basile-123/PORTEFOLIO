from django.urls import path
from . import views

urlpatterns = [
    # ---------- CRUD COMMANDES (tâche 11) ----------
    path("commandes/", views.afficher_commandes),                       # READ ALL
    path("commande/ajouter/", views.commande_formulaire),               # CREATE 1/2
    path("commande/traitement/", views.commande_traitement),            # CREATE 2/2
    path("commande/<int:id>/", views.commande_afficher_one),            # READ ONE (fiche)
    path("commande/modifier/<int:id>/", views.commande_modifier),       # UPDATE 1/2
    path("commande/sauvegarder/<int:id>/", views.commande_sauvegarder_modif),  # UPDATE 2/2
    path("commande/supprimer/<int:id>/", views.commande_supprimer),     # DELETE

    # ---------- LIGNES DE PRODUITS / QUANTITÉS (tâche 13) ----------
    path("commande/<int:id_commande>/ligne/ajouter/", views.ligne_formulaire),
    path("commande/<int:id_commande>/ligne/traitement/", views.ligne_traitement),
    path("ligne/supprimer/<int:id>/", views.ligne_supprimer),
]
