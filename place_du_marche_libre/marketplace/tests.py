from django.urls import resolve
from django.test import TestCase
from django.http import HttpResponse, HttpRequest
from marketplace.views import *

# Create your tests here.

class UsersTest(TestCase):
    def test_root_url_resolves_to_welcome_page_view(self):
        found = resolve('/')
        self.assertEqual(found.func, accueil)
    
    def test_welcome_page_returns_correct_html(self):
        request = HttpRequest()
        response = accueil(request)
        html = response.content.decode('utf8')
        message = "Ceci est la page d'accueil"
        self.assertTrue(html==message)
        
    def test_root_url_resolves_to_login_page_view(self):
        found = resolve('/login/')
        self.assertEqual(found.func, login_form)
        
    def test_root_url_resolves_to_sign_in_page_view(self):
        found = resolve('/sign_in/')
        self.assertEqual(found.func, sign_in_form)
    
    def test_root_url_resolves_to_new_ad_page_view(self):
        found = resolve('/marketplace/ajout_annonce/')
        self.assertEqual(found.func, ajouter)
        
class MarketplaceTest(TestCase):
    def test_root_url_resolves_to_marketplace_page_view(self):
        found = resolve('/marketplace/')
        self.assertEqual(found.func, liste_annonce)
        
    def test_marketplace_page_returns_correct_html(self):
        request = HttpRequest()
        response = liste_annonce(request)
        html = response.content.decode('utf8')
        message = "Voici la liste des annonces"
        self.assertTrue(html==message)
    
    def test_root_url_resolves_to_ad_page_view(self):
        found = resolve('/marketplace/ad/')
        self.assertEqual(found.func, afficher_annonce)
    
    def test_ad_page_returns_correct_html(self):
        request = HttpRequest()
        response = afficher_annonce(request)
        html = response.content.decode('utf8')
        message = "Voici les informations d'une annonce"
        self.assertTrue(html==message)
    
    