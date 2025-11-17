from django.urls import path
from . import views

urlpatterns = [
    path('',views.acceuil),
    path('ad/',views.afficher_annonce),
]