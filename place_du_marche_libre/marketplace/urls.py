from django.urls import path
from . import views
from django.views.generic import *
from django import forms

urlpatterns = [
    path('',views.liste_annonce),
    path('ad/',views.afficher_annonce),
    path('ajout_annonce/',views.ajouter),
]