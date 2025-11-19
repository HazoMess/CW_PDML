from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Annonce
from . import models
from django.template import loader
# Create your views here.

def accueil(request):
    message="Page de bienvenue"
    return HttpResponse(message)

def liste_annonce(request):
    annonces = Annonce.objects.filter(fini=False).order_by('-date_publication')  # récupère les annonces non terminées
    context = {
        'annonces': annonces,
    }
    return render(request, 'annonces/liste_annonce.html', context)

def afficher_annonce(request, annonce_id):
    #On affiche les informations d'une annonce
    # On récupère l'annonce correspondant à l'ID, sinon on renvoie une erreur 404
    annonce = get_object_or_404(Annonce, id=annonce_id)
    context = {
        'annonce': annonce,
    }
    return render(request, 'index.html', context)
#    template = loader.get_template("index.html")
#    return render(request, "index.html")
#        try:
#            annonce=Annonce.objects.get(id=annonce_id)
#        except Annonce.DoesNotExist :
#            return HttpResponse(" Annonce introuvable.", status=404)
#        nom_annonce=annonce.nom
#        vendeur=annonce.vendeur
#        nom_vendeur=f"{vendeur.prenom} {vendeur.nom}"
#        message=(
#        f"Le nom du produit est {nom_annonce}. "
#        f"Il a été produit par {nom_vendeur}"
#        )
#        return HttpResponse(message)


def produit_detail(request,product_name):
    #On appelle le produit dans la classe et on l'affiche
    message="Page détail produit"
    return HttpResponse(message)