from django.shortcuts import render
from django.http import HttpResponse
from .models import Annonce
from . import models

# Create your views here.

def accueil(request):
    message = "Ceci est la page d'accueil"
    return HttpResponse(message)

def liste_annonce(request):
    annonces = Annonce.objects.filter(fini=False).order_by('-date_publication')  # récupère les annonces non terminées
    context = {
        'annonces': annonces,
    }
    return render(request, 'annonces/liste_annonce.html', context)

def afficher_annonce(request, annonce_id):
    #On affiche les informations d'une annonce
        try:
            annonce=Annonce.objects.get(id=annonce_id)
        except Annonce.DoesNotExist :
            return HttpResponse(" Annonce introuvable.", status=404)
        nom_annonce=annonce.nom
        vendeur=annonce.vendeur
        nom_vendeur=f"{vendeur.prenom} {vendeur.nom}"
        message=(
        f"Le nom du produit est {nom_annonce}. "
        f"Il a été produit par {nom_vendeur}"
        )
        return HttpResponse(message)


def produit_detail(request,product_name):
    #On appelle le produit dans la classe et on l'affiche
    message="Page détail produit"
    return HttpResponse(message)