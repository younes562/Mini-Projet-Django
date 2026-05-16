from django import forms
from .models import Etudiant, Matiere, Note
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

# Form standard pour Etudiant (ajout manuel)
class EtudiantForm(forms.Form):
    cne      = forms.CharField(label='CNE', max_length=15)
    nom      = forms.CharField(label='Nom', max_length=100)
    prenom   = forms.CharField(label='Prenom', max_length=100)
    filiere  = forms.CharField(label='Filiere', max_length=50)
    email    = forms.EmailField(label='Email')

# ModelForms pour modification + ajout Matiere/Note
class EtudiantModelForm(forms.ModelForm):
    class Meta:
        model  = Etudiant
        fields = '__all__'

class MatiereForm(forms.ModelForm):
    class Meta:
        model  = Matiere
        fields = '__all__'

class NoteForm(forms.ModelForm):
    class Meta:
        model  = Note
        fields = '__all__'


class RegisterForm(UserCreationForm):
    email = forms.EmailField(label='Adresse Email', required=True)
    class Meta:
        model  = User
        fields = ['username', 'email', 'password1', 'password2']