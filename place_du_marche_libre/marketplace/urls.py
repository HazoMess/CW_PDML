from django.urls import path, re_path
from marketplace import views

urlpatterns = [
    path("",views.index),
    path('produit/<str:product_name>/', views.produit_detail),
    path("ad/", views.depot_annonce)
]