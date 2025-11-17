from django.urls import resolve
from django.test import TestCase
from django.http import HttpResponse, HttpRequest
from marketplace.views import accueil, afficher_annonce

# Create your tests here.

class WelcomePageTest(TestCase):
    def test_root_url_resolves_to_welcome_page_view(self):
        found = resolve('/marketplace/')
        self.assertEqual(found.func, accueil)
    
    def test_welcome_page_returns_correct_html(self):
        request = HttpRequest()
        response = accueil(request)
        html = response.content.decode('utf8')
        message = "Ceci est la page d'accueil"
        self.assertTrue(html==message)
        
class AdPageTest(TestCase):
    def test_root_url_resolves_to_ad_page_view(self):
        found = resolve('/marketplace/ad/')
        self.assertEqual(found.func, afficher_annonce)
    
    def test_ad_page_returns_correct_html(self):
        request = HttpRequest()
        response = afficher_annonce(request)
        html = response.content.decode('utf8')
        message = "Voici les informations d'une annonce"
        self.assertTrue(html==message)
    