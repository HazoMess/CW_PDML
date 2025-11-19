from django import forms
from .models import Annonce

class Sign_in(forms.Form):
    nom = forms.CharField(max_length=50)
    prenom = forms.CharField(max_length=50)
    numero = forms.IntegerField(required=False)
    email = forms.EmailField()
    mot_de_passe = forms.CharField(widget=forms.PasswordInput)
    confirmez_mot_de_passe = forms.CharField(widget=forms.PasswordInput)
    
class Login(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
    
class AddAnnonce(forms.ModelForm):
    class Meta :
        model = Annonce
        fields=['nom','description','prix','image']