from django.urls import path
from . import views

urlpatterns = [
    path('',views.accueil),
    path('ad/',views.afficher_annonce),
    path('produit/<str:product_name>/', views.produit_detail),

]