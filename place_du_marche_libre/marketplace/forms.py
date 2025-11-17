from django import forms

class DepotAnnonce(forms.Form) :
    nom = forms.CharField(max_length=30, required = True)
    prenom = forms.CharField(max_length=30, required = True)
    prix = forms.DecimalField(max_digits=10, decimal_places=2, required = True)
    mail_contact = forms.CharField(required = True)    
    description = forms.CharField(max_length=2000, required = False)
    image = forms.ImageField()