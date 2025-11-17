from django.shortcuts import render
from django.http import HttpResponse
import re

def index(request):
    message = "Ceci est la page d'acceuil" 
    return HttpResponse(message)

def liste_produits(request):
    message = "Ceci est la liste des produits"
    return HttpResponse(message)

def produit_unique(request):
    message = "Ceci est la page du produit unique"
    return HttpResponse(message)

def depot_d_annonce(request):
    message = "Ceci est la page de depot d'annonce"
    return HttpResponse(message)

