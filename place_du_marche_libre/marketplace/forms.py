from django import forms

class Sign_in(forms.Form):
    username = forms.CharField(max_length = 50)
    nom = forms.CharField(max_length=50)
    prenom = forms.CharField(max_length=50)
    numero = forms.IntegerField(required=False)
    email = forms.EmailField()
    mot_de_passe = forms.CharField(widget=forms.PasswordInput)
    confirmez_mot_de_passe = forms.CharField(widget=forms.PasswordInput)
    
class Login(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
    
class AddAnnonce(forms.Form):
    nom = forms.CharField(max_length=100,required=True)
    description = forms.CharField(max_length=2000,required=False)
    prix = forms.DecimalField(decimal_places=2,required=True)
    image = forms.ImageField(allow_empty_file=True,required=False)

class Search(forms.Form):
    query = forms.CharField(label='Rechercher', max_length=100)
    tri = forms.ChoiceField(
        label='Trier par',
        choices=[
            ('prix_croissant', 'Prix croissant'),
            ('prix_decroissant', 'Prix décroissant'),
            ('date_croissante', 'Le plus récent'),
            ('date_decroissante','Le plus ancien'),
        ],
        required=False,
        widget=forms.RadioSelect
    )
    
class FavorisForm(forms.Form):
    favoris = forms.ChoiceField(
        label = 'Favoris',
        choices = [ ('ajouter', 'Ajouter aux favoris'), 
                   ('retirer', 'Retirer des favoris'), ],
        required = False,
        widget = forms.RadioSelect
    )
                