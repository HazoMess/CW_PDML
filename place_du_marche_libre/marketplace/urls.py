from django.urls import path
from . import views

urlpatterns = [
    path('',views.accueil),
    path('ad/',views.liste_annonce),
    path('ad/<int:annonce_id>/', views.afficher_annonce, name='afficher_annonce'),

]