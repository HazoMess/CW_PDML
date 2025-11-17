from django.shortcuts import render
from django.http import HttpResponse

from marketplace.forms import DepotAnnonce
# Create your views here.

def accueil(request):
    message = "Ceci est la page d'accueil"
    return HttpResponse(message)

def liste_annonce(request):
    #On liste les annonces avec Product.objects.all() et on les affiche
    message = "Voici la liste des annonces"
    return HttpResponse(message)

def afficher_annonce(request):
    #On affiche les informations d'une annonce
    message = "Voici les informations d'une annonce"
    return HttpResponse(message)



def depot(request) :
    form = DepotAnnonce()
    return render(request, 'marketplace/depot.html', {'form': form})