<<<<<<< place_du_marche_libre/marketplace/views.py
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Annonce
from . import models
from django.template import loader
=======
from django.shortcuts import render, get_object_or_404, redirect
from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib.auth.models import User
from marketplace.forms import Sign_in, Login, AddAnnonce
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Membre,Annonce
>>>>>>> place_du_marche_libre/marketplace/views.py
# Create your views here.

def accueil(request):
    message="Page de bienvenue"
    return HttpResponse(message)

def liste_annonce(request):
    annonces = Annonce.objects.filter(fini=False).order_by('-date_publication')  # récupère les annonces non terminées
    context = {
        'annonces': annonces,
    }
    return render(request, 'annonces/liste_annonce.html', context)

def afficher_annonce(request, annonce_id):
<<<<<<< place_du_marche_libre/marketplace/views.py
    #On affiche les informations d'une annonce
    # On récupère l'annonce correspondant à l'ID, sinon on renvoie une erreur 404
    annonce = get_object_or_404(Annonce, id=annonce_id)
    context = {
        'annonce': annonce,
    }
    return render(request, 'index.html',context)

def login_form(request):
    logout(request)
    form = Login() # création d'un formulaire pour se connecter
    erreur = False # erreur lorsque les identifiants sont erronés
    if request.method == 'POST':
        # on récupère les informations envoyées via le formulaire
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user) # l'utilisateur est connecté et sa session va rester ouverte lorsqu'il va changer de page
            return HttpResponseRedirect('/marketplace/')
        else:
            erreur = True
            return render(request,'marketplace/login.html', {'form' : form, 'error' : erreur})
    return render(request,'marketplace/login.html', {'form' : form, 'error' : erreur})

def sign_in_form(request):
    form = Sign_in() #création d'un formulaire pour se créer un compte
    erreur_mdp = False # erreur lorsque les mots de passe ne correspondent pas
    erreur_login = None #erreur lorsque le nom d'utilisateur existe déjà
    if request.method == "POST":
        # on récupère les informations envoyées via le formulaire
        nom = request.POST.get("nom")
        prenom = request.POST.get("prenom")
        email = request.POST.get("email")
        numero = request.POST.get("numero")
        mdp = request.POST.get("mot_de_passe")
        confirm_mdp = request.POST.get("confirmez_mot_de_passe")
        # on crée un nom d'utilisateur
        username = prenom + "_" + nom
        # on vérifie que le nom d'utilisateur n'est pas déjà utilisé
        user = User.objects.filter(username=username)
        if user:
            erreur_login = username
            return render(request,'marketplace/sign_in.html', {'form' : form, 'erreur_mdp' : erreur_mdp, 'erreur_login' : erreur_login})
        else:
            if mdp == confirm_mdp:
                user = User.objects.create_user(username=username, email=email,password=mdp)
                Membre.objects.create(nom=nom,prenom=prenom,numero=numero,mail_contact=email)
                return HttpResponseRedirect("/login/",preserve_request=False)
            else:
                erreur_mdp = True
                return render(request,'marketplace/sign_in.html', {'form' : form, 'erreur_mdp' : erreur_mdp})
    return render(request,'marketplace/sign_in.html', {'form' : form, 'erreur_mdp' : erreur_mdp})

def ajouter(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            identite = request.user.username.split("_")
            vendeur = Membre.objects.get(prenom=identite[0], nom=identite[1])
        else:
            return render(request, 'marketplace/new_ad.html', {'form': AddAnnonce(), 'error': True})

        # ⚡ Important : passer request.FILES pour l'image
        form = AddAnnonce(request.POST, request.FILES)
        if form.is_valid():
            produit = form.save(commit=False)  # ne sauvegarde pas encore
            produit.vendeur = vendeur
            produit.save()                     # sauvegarde et stocke automatiquement l'image
            return redirect('/marketplace/ad/')
    else:
        form = AddAnnonce()

    return render(request, 'marketplace/new_ad.html', {'form': form, 'error': False})