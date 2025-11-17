from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib.auth.models import User
from marketplace.forms import Sign_in, Login
from django.contrib.auth import authenticate, login
# Create your views here.

def accueil(request):
    message = "Ceci est la page d'accueil"
    return HttpResponse(message)

def liste_annonce(request):
    #On liste les annonces avec Product.objects.all() et on les affiche
    message = "Voici la liste des annonces"
    return HttpResponse(message)

def afficher_annonce(request):
    #On affiche les informations d'une annonce
    message = "Voici les informations d'une annonce"
    return HttpResponse(message)

def login_form(request):
    form = Login() #création d'un formulaire pour se connecter
    erreur = False #Lorsque les identifiants sont erronés
    if request.method == 'POST':
        # on récupère les informations envoyées via le formulaire
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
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
                return HttpResponseRedirect("/login/",preserve_request=False)
            else:
                erreur_mdp = True
                return render(request,'marketplace/sign_in.html', {'form' : form, 'erreur_mdp' : erreur_mdp})
    return render(request,'marketplace/sign_in.html', {'form' : form, 'erreur_mdp' : erreur_mdp})