from django import forms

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
    