from django.conf import settings
from django.urls import include, path
from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^$', views.index, name='index'),
    path("liste_produits/", views.liste_produits, name="liste_produits"),
    path("produit_unique/", views.produit_unique, name='produit_unique'),
    path("depot_d_annonce/", views.depot_d_annonce, name='depot_d_annonce'),
]

