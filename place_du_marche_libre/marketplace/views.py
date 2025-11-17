from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib.auth.models import User
from marketplace.forms import Sign_in, Login
from django.contrib.auth import authenticate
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

def login(request):
    form = Login()
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username,password=password)
        return HttpResponseRedirect('/marketplace/')
    return render(request,'marketplace/login.html', {'form' : form})

def sign_in(request):
    form = Sign_in()
    error = False # erreur lorsque les mots de passe ne correspondent pas
    if request.method == "POST":
        nom = request.POST.get("nom")
        prenom = request.POST.get("prenom")
        email = request.POST.get("email")
        mdp = request.POST.get("mot_de_passe")
        confirm_mdp = request.POST.get("confirmez_mot_de_passe")
        if mdp == confirm_mdp:
            user = User.objects.create_user(username=prenom + "_" + nom, email=email,password=mdp)
            return HttpResponseRedirect("/login/",preserve_request=False)
        else:
            error = True
            return render(request,'marketplace/sign_in.html', {'form' : form, 'error' : error})
    else:
        return render(request,'marketplace/sign_in.html', {'form' : form, 'error' : error})