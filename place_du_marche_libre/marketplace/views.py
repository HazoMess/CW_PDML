from django.shortcuts import render
from django.http import HttpResponse
from .models import Annonce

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

def afficher_annonce(request):
    #On affiche les informations d'une annonce
    message = "Voici les informations d'une annonce"
    return HttpResponse(message)

def produit_detail(request,product_name):
    #On appelle le produit dans la classe et on l'affiche
    message="Page détail produit"
    return HttpResponse(message)