from django.shortcuts import render
from django.http import HttpResponse
from . import models
import re
# Create your views here.

def index(request):
    message="Ceci est la page marketplace, où il y aura les annonces "
    return HttpResponse(message)

def produit_detail(request,product_name):
    ## A coder, fait référence à la classe product et affiche le détail du produit avec un html
    message="Page détaillée du produit"
    return HttpResponse(message)

def depot_annonce(request):
    ## A coder, ajoute dans la table des annonces une nouvelle annonce 
    message="Page où l'on peut créer une nouvelle annonce"
    return HttpResponse(message)