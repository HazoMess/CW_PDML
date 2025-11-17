from django.db import models
  
class Membre(models.Model):     # Classe des membres vendeurs 
  nom = models.CharField(max_length=50)
  prenom = models.CharField(max_length=50)
  numero = models.IntegerField(max_length=10, unique=True, blank=True) # Numéro de téléphone optionnel
  mail_contact = models.EmailField() # Email de contact (pas forcément unique)
  
class Login(models.Model):    # Classe de connexion
  mail = models.EmailField(unique=True)
  mdp = models.CharField(max_length=50, min_length=8)
  membre = models.OneToOneField(Membre, related_name='login_info', on_delete=models.CASCADE) # Relation un-à-un avec Membre
  
class Annonce(models.Model):    # Classe des annonces
  nom = models.CharField(max_length=50)
  description = models.CharField(max_length=2000)
  prix = models.DecimalField(max_digits=10, decimal_places=2) # 2 décimales pour les centimes
  image = models.ImageField(upload_to='annonces/', blank=True, null=True) # Image optionnelle
  date_publication = models.DateTimeField(auto_now_add=True) # Date de publication automatique
  fini = models.BooleanField(default=False) # Annonce en cours par défaut 
  vendeur = models.ForeignKey(Membre, on_delete=models.CASCADE) # Relation plusieurs-à-un avec Membre

