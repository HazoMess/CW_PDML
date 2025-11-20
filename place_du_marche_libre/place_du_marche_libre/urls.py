"""
URL configuration for place_du_marche_libre project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from marketplace import views

from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from marketplace import views
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('marketplace/',include('marketplace.urls')),
    path('',views.accueil),
    path('sign_in/',views.sign_in_form,name='sign_in_form'),
    path('login/',views.login_form,name='login_form'),
    path('profil/',views.profil),
    path('profil/terminer/<int:annonce_id>/',views.terminer),
    path('profil/deconnexion',views.deconnexion),
]

if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from marketplace import views
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('marketplace/',include('marketplace.urls')),
    path('',views.accueil,name='accueil'),
    path('sign_in/',views.sign_in_form,name='sign_in_form'),
    path('login/',views.login_form,name='login_form'),
    path('profil/',views.profil,name='profil'),
    path('profil/terminer/<int:annonce_id>/',views.terminer),
    path('profil/deconnexion/',views.deconnexion),
]

if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
