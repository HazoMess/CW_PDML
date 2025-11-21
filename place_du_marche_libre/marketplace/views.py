from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib.auth.models import User
from marketplace.forms import Sign_in, Login, AddAnnonce, Search, FavorisForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Membre,Annonce,Favoris
# Create your views here.

def accueil(request):
    return render(request, "marketplace/page_accueil.html")

def annonces(request):
    search_bar = Search() # création d'un formulaire de recherche
    
    if request.method == 'POST': # si le formulaire a été soumis
        query = request.POST.get('query') # on récupère la requête de recherche
        tri = request.POST.get('tri') # on récupère le type de tri sélectionné
        if tri == 'prix_croissant':  # si le tri par prix croissant est coché
            annonces = Annonce.objects.filter(nom__icontains=query, fini=False).order_by('prix')
        elif tri == 'prix_decroissant':
            annonces = Annonce.objects.filter(nom__icontains=query, fini=False).order_by('-prix')
        elif tri == 'date_croissante':  # si le tri par date croissante est coché
            annonces = Annonce.objects.filter(nom__icontains=query, fini=False).order_by('-date_publication')
        elif tri == 'date_decroissante':
            annonces = Annonce.objects.filter(nom__icontains=query, fini=False).order_by('date_publication')
        else : 
            annonces = Annonce.objects.filter(nom__icontains=query, fini=False)  # récupère les annonces non terminées correspondant à la requête
    
    else : 
        annonces = Annonce.objects.filter(fini=False)  # récupère les annonces non terminées
        
    context = {
        'annonces': annonces, 'search_bar' : search_bar
    }
    return render(request, 'marketplace/liste_annonce.html', context)


def afficher_annonce(request, annonce_id):
    # On récupère l'annonce correspondant à l'ID, sinon on renvoie une erreur 404
    fav = FavorisForm() # création d'un formulaire pour ajouter/retirer des favoris
    connexion = request.user.is_authenticated # les favoris apparaissent si l'utilisateur est connecté
    if request.method == 'POST': # si le formulaire a été soumis
        #if request.user.is_authenticated:
        choix = request.POST.get('favoris') # on récupère le choix de l'utilisateur (ajouter ou retirer des favoris)
        if choix == 'ajouter' : 
            Favoris.objects.create(membre=Membre.objects.filter(username=request.user.username).first(), annonce=get_object_or_404(Annonce, id=annonce_id))
        elif choix == 'retirer' :
            Favoris.objects.filter(membre=Membre.objects.filter(username=request.user.username).first(), annonce=get_object_or_404(Annonce, id=annonce_id)).delete()
    annonce = get_object_or_404(Annonce, id=annonce_id)
    context = {
            'annonce': annonce, 'fav': fav, 'connexion' : connexion
    }
    return render(request, 'index.html', context)

def login_form(request):
    erreur = False # erreur lorsque les identifiants sont erronés
    if request.method == 'POST':
        form = Login(request.POST)
        form = Login(request.POST)
        # on récupère les informations envoyées via le formulaire
        if form.is_valid():
            data = form.cleaned_data
            username = data['username']
            password = data['password']
            user = authenticate(request,username=username,password=password)
            if user is not None:
                login(request,user) # l'utilisateur est connecté et sa session va rester ouverte lorsqu'il va changer de page
                return redirect('/marketplace/')
        if form.is_valid():
            data = form.cleaned_data
            username = data['username']
            password = data['password']
            user = authenticate(request,username=username,password=password)
            if user is not None:
                login(request,user) # l'utilisateur est connecté et sa session va rester ouverte lorsqu'il va changer de page
                return redirect('/marketplace/')
            erreur = True
            return render(request,'marketplace/login.html', {'form' : form, 'error' : erreur})
    form = Login() # création d'un formulaire pour se connecter
    form = Login() # création d'un formulaire pour se connecter
    return render(request,'marketplace/login.html', {'form' : form, 'error' : erreur})

def sign_in_form(request):
    form = Sign_in() #création d'un formulaire pour se créer un compte
    erreur_mdp = False # erreur lorsque les mots de passe ne correspondent pas
    erreur_login = None #erreur lorsque le nom d'utilisateur existe déjà
    if request.method == "POST":
        form = Sign_in(request.POST)
        form = Sign_in(request.POST)
        # on récupère les informations envoyées via le formulaire
        if form.is_valid():
            data = form.cleaned_data
            username = data.get("username")
            nom = data.get("nom")
            prenom = data.get("prenom")
            email = data.get("email")
            numero = data.get("numero")
            mdp = data.get("mot_de_passe")
            confirm_mdp = data.get("confirmez_mot_de_passe")
            # on vérifie que le nom d'utilisateur n'est pas déjà utilisé
            user = User.objects.filter(username=username)
            if user:
                erreur_login = username
                return render(request,'marketplace/sign_in.html', {'form' : form, 'erreur_mdp' : erreur_mdp, 'erreur_login' : erreur_login})
            else:
                if mdp == confirm_mdp:
                    user = User.objects.create_user(username=username, email=email,password=mdp)
                    Membre.objects.create(username=username,nom=nom,prenom=prenom,numero=numero,mail_contact=email)
                    return redirect('/login/')
                else:
                    erreur_mdp = True
                    return render(request,'marketplace/sign_in.html', {'form' : form, 'erreur_mdp' : erreur_mdp})
    return render(request,'marketplace/sign_in.html', {'form' : form, 'erreur_mdp' : erreur_mdp})

def ajouter_annonce(request):
    form = AddAnnonce()
    if request.method == 'POST':
        if request.user.is_authenticated:
            vendeur = Membre.objects.get(username=request.user.username)
        else:
            # Gérer le cas où le Membre n'existe pas
            return render(request, 'marketplace/new_ad.html', {
                'form': form, 
                'error': True
            })
        form = AddAnnonce(request.POST,request.FILES)
        if form.is_valid():
            data = form.cleaned_data
            produit = Annonce(nom=data['nom'],description=data['description'],prix=data['prix'],image=data['image'],vendeur=vendeur)
            produit.save()
            id = str(produit.id)
            return redirect('/marketplace/ad/' + id + '/')
    return render(request,'marketplace/new_ad.html',{'form':form,'error':False})

def terminer(request, annonce_id):
    if request.method == 'POST':
        annonce = get_object_or_404(Annonce, id=annonce_id)
        # Vérifier que l'utilisateur est le propriétaire
        if annonce.vendeur.mail_contact == request.user.email:
            annonce.fini = True
            annonce.save()
            # Message de succès
            messages.success(request, "L'annonce a été marquée comme terminée !")
    return redirect('../../../profil')  # Redirige vers la page profil

def profil(request):
    if request.user.is_authenticated:
        try:
            # Essayer de récupérer le membre associé à l'utilisateur
            membre = Membre.objects.get(mail_contact=request.user.email)
            
        except Membre.DoesNotExist:
            # Si le membre n'existe pas, le créer automatiquement
            membre = Membre.objects.create(
                user=request.user,  
                nom=request.user.last_name or "Non renseigné",
                prenom=request.user.first_name or "Non renseigné", 
                mail_contact=request.user.email
            )
        
        # Récupérer les annonces du membre
        liste = Annonce.objects.filter(vendeur=membre).order_by('-date_publication')
        
        context = {
            'liste': liste,
            'membre': membre,  # Ajouter le membre au contexte
        }
        return render(request, 'marketplace/profil.html', context)
    else:
        return redirect('/login/')

def deconnexion(request):
    logout(request)
    return HttpResponseRedirect('../../login')

            return render(request, 'marketplace/Ajout_annonce.html', {'form': AddAnnonce(), 'error': True})

        # ⚡ Important : passer request.FILES pour l'image
        form = AddAnnonce(request.POST, request.FILES)
        if form.is_valid():
            produit = form.save(commit=False)  # ne sauvegarde pas encore
            produit.vendeur = vendeur
            produit.save()                     # sauvegarde et stocke automatiquement l'image
            return redirect('/marketplace/ad/')
    else:
        form = AddAnnonce()

    return render(request, 'marketplace/Ajout_annonce.html', {'form': form, 'error': False})

def terminer(request, annonce_id):
    if request.method == 'POST':
        annonce = get_object_or_404(Annonce, id=annonce_id)
        # Vérifier que l'utilisateur est le propriétaire
        if annonce.vendeur.mail_contact == request.user.email:
            annonce.fini = True
            annonce.save()
    return redirect('../../../profil')  # Redirige vers la page profil

def profil(request):
    if request.user.is_authenticated:
        # Essayer de récupérer le membre associé à l'utilisateur
        membre = Membre.objects.get(username=request.user.username)
        
        # Récupérer les annonces du membre
        liste = Annonce.objects.filter(vendeur=membre).order_by('-date_publication')
        favoris = Favoris.objects.filter(membre=membre)
        context = {
            'liste': liste,
            'membre': membre,  # Ajouter le membre au contexte
            'liste_favoris': favoris
        }
        return render(request, 'marketplace/profil.html', context)
    else:
        return redirect('/login/')

def deconnexion(request):
    logout(request)
    return HttpResponseRedirect('../../login')
