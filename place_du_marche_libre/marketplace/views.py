from django.shortcuts import render, get_object_or_404
from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib.auth.models import User
from marketplace.forms import Sign_in, Login, AddAnnonce, Search, FavorisForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Membre,Annonce, Favoris
# Create your views here.

def accueil(request):
    message = "Ceci est la page d'accueil"
    return HttpResponse(message)

def annonces(request):
    search_bar = Search() # création d'un formulaire de recherche
    
    if request.method == 'POST': # si le formulaire a été soumis
        query = request.POST.get('query') # on récupère la requête de recherche
        tri = request.POST.get('tri') # on récupère le type de tri sélectionné
        if tri == 'prix_croissant':  # si le tri par prix croissant est coché
                annonces = Annonce.objects.filter(nom__icontains=query, fini=False).order_by('prix')
        elif tri == 'date_croissante':  # si le tri par date croissante est coché
                annonces = Annonce.objects.filter(nom__icontains=query, fini=False).order_by('date_publication')
        else : 
            annonces = Annonce.objects.filter(nom__icontains=query, fini=False)  # récupère les annonces non terminées correspondant à la requête
    
    else : 
        annonces = Annonce.objects.filter(fini=False)  # récupère les annonces non terminées
        
    context = {
            'annonces': annonces, 'search_bar': search_bar
     } 
    return render(request, 'annonces/liste_annonce.html', context) 

def afficher_annonce(request, annonce_id):
    # On récupère l'annonce correspondant à l'ID, sinon on renvoie une erreur 404
    fav = FavorisForm() # création d'un formulaire pour ajouter/retirer des favoris
    if request.method == 'POST': # si le formulaire a été soumis
        choix = request.POST.get('favoris') # on récupère le choix de l'utilisateur (ajouter ou retirer des favoris)
        if choix == 'ajouter' : 
            Favoris.objects.create(membre=request.user.membre, annonce=get_object_or_404(Annonce, id=annonce_id))
        elif choix == 'retirer' :
            Favoris.objects.filter(membre=request.user.membre, annonce=get_object_or_404(Annonce, id=annonce_id)).delete()
            
    annonce = get_object_or_404(Annonce, id=annonce_id)
    context = {
            'annonce': annonce, 'fav': fav,
    }
    return render(request, 'annonces/affiche_annonce.html', context)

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
            vendeur = Membre.objects.get(prenom=identite[0],nom=identite[1])
        else:
            # Gérer le cas où le Membre n'existe pas
            return render(request, 'marketplace/new_ad.html', {
                'form': AddAnnonce(), 
                'error': True
            })
        form = AddAnnonce(request.POST,request.FILES) 
        carac = request.POST
        print(carac)
        produit = Annonce(nom=carac['nom'],description=carac['description'],prix=carac['prix'],image=carac['image'],vendeur=vendeur)
        produit.save()
    else:
        form = AddAnnonce()
    return render(request,'marketplace/new_ad.html',{'form':form,'error':False})

def search(request):
    search_bar = Search()
    if request.method == 'POST':
        query = request.POST.get('query')
        
        
    