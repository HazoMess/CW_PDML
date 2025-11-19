from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static




urlpatterns = [
    path('',views.accueil),
    path('ad/',views.liste_annonce),
    path('ad/<int:annonce_id>/', views.afficher_annonce, name='afficher_annonce'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)