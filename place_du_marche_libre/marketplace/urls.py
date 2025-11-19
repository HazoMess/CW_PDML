from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import *
from django import forms



urlpatterns = [
    path('',views.accueil),
    path('ad/',views.liste_annonce),
    path('ad/<int:annonce_id>/', views.afficher_annonce, name='afficher_annonce'),
    path('ajout_annonce/',views.ajouter),
    path('profil/', views.profil, name='profil')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
