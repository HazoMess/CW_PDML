from django.urls import resolve,reverse
from django.urls import resolve,reverse
from django.test import TestCase
from django.http import HttpResponse, HttpRequest
from marketplace.views import *
from .models import Membre,Annonce
from django.contrib.auth import get_user

from .models import Membre,Annonce
from django.contrib.auth import get_user


# Create your tests here.

class UsersTest(TestCase):
    def test_sign_in_get(self):
        response = self.client.get(reverse('sign_in_form'))
        self.assertEqual(response.status_code, 200) #status_code 200 = OK la requête a été traité avec succès
        self.assertContains(response, "<form")  # Vérifie que le formulaire Sign_in est présent
    
    def test_sign_in_post(self):
        response = self.client.post(reverse('sign_in_form'),{'username':'test','nom':'test','prenom':'test','numero':10,"mot_de_passe":'test',"confirmez_mot_de_passe":'test','email':'test@test.fr'})
        self.assertEqual(response.status_code, 302) # Vérifie qu'il y a redirection
        self.assertEqual(User.objects.count(), 1)
        user = User.objects.first()
        self.assertEqual(user.username, 'test')
    
    def test_login_get(self):
        response = self.client.get(reverse('login_form'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "<form")  # Vérifie que le formulaire Login est présent
    
    def test_login_post(self):
        User.objects.create_user(username='test', password='test')
        response = self.client.post(reverse('login_form'),{'username':'test','password':'test'})
        self.assertEqual(response.status_code, 302) # Vérifie qu'il y a redirection
        user = get_user(self.client)
        self.assertEqual(user.username, 'test')

class MarketplaceTest(TestCase):
    def test_page_accueil(self):
        response = self.client.get(reverse('accueil'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'marketplace/page_accueil.html')

    def test_ajout_annonce(self):
        # Création de l'utilisateur et du membre lié
        self.user = User.objects.create_user(username='test', password='test')
        self.membre = Membre.objects.create(username='test',nom='test', prenom='test', numero=1, mail_contact='test@test.fr')
        self.client.login(username='test', password='test')
        # Données du formulaire (sans vendeur, car récupéré via request.user dans la vue)
        annonce_details = {
            'nom': 'test',
            'description': 'test',
            'prix': 1,
        }
        response = self.client.post(reverse('ajouter_annonce'), annonce_details)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Annonce.objects.count(), 1)
        annonce = Annonce.objects.first()
        self.assertEqual(annonce.nom, 'test')
        self.assertEqual(annonce.vendeur, self.membre)

    def test_profil(self):
        User.objects.create_user(username='test', password='test')
        Membre.objects.create(username='test',nom='test',prenom='test',mail_contact='test@test.fr')
        self.client.login(username='test',password='test')
        response = self.client.get(reverse('profil'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('liste', response.context)
        self.assertIn('membre', response.context)
        self.assertIn('liste_favoris', response.context)