from django.db import models

# Create your models here.

class Membre(models.Model) :
    nom = models.CharField(max_length=50, unique=False)
    prénom = models.CharField(max_length=50, unique=False)
    mail_contact = models.CharField(max_length=200, unique=False)
    numero = models.DecimalField(max_length=200, unique=False, blank=True)
    
class Annonce(models.Model) : 
    prix = models.DecimalField(max_length=200, unique=False)
    nom = models.CharField(max_length=200, unique=False)
    description = models.CharField(max_length=10000, unique=False)
    image = models.ImageField()
    fini = models.BooleanField() # permet de savoir si l'annonce est expirée #
    date_publication = models.CharField(max_length=200, unique=False)
    client = models.ForeignKey(Membre, on_delete=models.CASCADE)
    
class Login(models.Model) :
    mail = models.CharField(max_length=200, unique=True)
    mdp = models.CharField(min_length=8, unique=False)
    client = models.ForeignKey(Membre, on_delete=models.CASCADE)