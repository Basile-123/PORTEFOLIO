from django.forms import ModelForm
from django.utils.translation import gettext_lazy as _
from django import forms
from . import models


class CommandeForm(ModelForm):
    class Meta:
        model = models.Commande
        fields = ['client', 'date']
        labels = {
            'client': _('Client :'),
            'date': _('Date de la commande :'),
        }
        widgets = {
            'client': forms.Select(attrs={'class': 'class_css_input'}),
            'date': forms.DateInput(attrs={'class': 'class_css_input',
                                           'type': 'date'}),
        }


class LigneProduitForm(ModelForm):
    class Meta:
        model = models.LigneProduit
        fields = ['commande', 'produit', 'quantite']
        labels = {
            'commande': _('Commande :'),
            'produit': _('Produit :'),
            'quantite': _('Quantité :'),
        }
        widgets = {
            'commande': forms.Select(attrs={'class': 'class_css_input'}),
            'produit': forms.Select(attrs={'class': 'class_css_input'}),
            'quantite': forms.NumberInput(attrs={'class': 'class_css_input',
                                                 'min': '1',
                                                 'placeholder': 'Quantité...'}),
        }
