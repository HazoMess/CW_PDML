from django.db import models
  
class Membre(models.Model):     # Classe des membres vendeurs 
  username = models.CharField(max_length=50,null=True)
  nom = models.CharField(max_length=50)
  prenom = models.CharField(max_length=50)
  numero = models.IntegerField(blank=True,null=True) # Numéro de téléphone optionnel
  mail_contact = models.EmailField() # Email de contact (pas forcément unique)

class Annonce(models.Model):    # Classe des annonces
  nom = models.CharField(max_length=50)
  description = models.CharField(max_length=2000)
  prix = models.DecimalField(max_digits=10, decimal_places=2) # 2 décimales pour les centimes
  image = models.ImageField(upload_to='annonces/', blank=True,default='test.jpg') # Image optionnelle
  date_publication = models.DateTimeField(auto_now_add=True) # Date de publication automatique
  fini = models.BooleanField(default=False) # Annonce en cours par défaut 
  vendeur = models.ForeignKey(Membre, on_delete=models.CASCADE) # Relation plusieurs-à-un avec Membre

class Favoris(models.Model):  # Classe des favoris  
    membre = models.ForeignKey(Membre, on_delete=models.CASCADE)  # Relation plusieurs-à-un avec Membre
    annonce = models.ForeignKey(Annonce, on_delete=models.CASCADE)  # Relation plusieurs-à-un avec Annonce

