from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import (
    login_required, user_passes_test
)
from .models import Etudiant, Matiere, Note
from .forms import (EtudiantForm, EtudiantModelForm,
                    MatiereForm, NoteForm, RegisterForm)

# ── MAPPING ob → nom modele ──────────────────────────
MODEL_NAMES = {0: 'etudiant', 1: 'matiere', 2: 'note'}

# ── LISTES ───────────────────────────────────────────
@login_required
def liste_etudiants(request):
    return render(request, 'Etudiants/etudiants.html',
                  {'etudiants': Etudiant.objects.all()})

@login_required
def liste_matieres(request):
    return render(request, 'Etudiants/matieres.html',
                  {'matieres': Matiere.objects.all()})

@login_required
def liste_notes(request):
    notes = Note.objects.select_related('etudiant', 'matiere').all()
    return render(request, 'Etudiants/notes.html',
                  {'notes': notes})

# ── AJOUT ────────────────────────────────────────────
@login_required
def ajouter_etudiant(request):
    if request.method == 'POST':
        form = EtudiantForm(request.POST)
        if form.is_valid():
            Etudiant.objects.create(**form.cleaned_data)
            return redirect('etudiants')
    else:
        form = EtudiantForm()
    return render(request, 'Etudiants/forms.html',
                  {'form': form, 'titre': 'Ajouter un Etudiant'})

@login_required
def ajouter_matiere(request):
    if request.method == 'POST':
        form = MatiereForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('matieres')
    else:
        form = MatiereForm()
    return render(request, 'Etudiants/forms.html',
                  {'form': form, 'titre': 'Ajouter une Matiere'})

@login_required
def ajouter_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('notes')
    else:
        form = NoteForm()
    return render(request, 'Etudiants/forms.html',
                  {'form': form, 'titre': 'Ajouter une Note'})

# ── UPDATE GENERIQUE ─────────────────────────────────
@login_required
def update(request, ob, pk, pk2):
    # Verification permission
    permission = f'Etudiants.change_{MODEL_NAMES.get(ob)}'
    if not request.user.has_perm(permission):
        return render(request, 'Etudiants/403.html')

    config = {
        0: (Etudiant, EtudiantModelForm, 'cne',  'etudiants'),
        1: (Matiere,  MatiereForm,       'code', 'matieres'),
    }
    if ob == 2:  # Note : cle composee
        instance   = get_object_or_404(Note,
                         etudiant_id=pk, matiere_id=pk2)
        form_class = NoteForm
        redir      = 'notes'
    else:
        model, form_class, pk_field, redir = config[ob]
        instance = get_object_or_404(model, **{pk_field: pk})

    if request.method == 'POST':
        form = form_class(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            return redirect(redir)
    else:
        form = form_class(instance=instance)
    return render(request, 'Etudiants/forms.html',
                  {'form': form, 'titre': 'Modifier'})

# ── DELETE GENERIQUE ─────────────────────────────────
@login_required
def delete(request, ob, pk, pk2):
    # Verification permission
    permission = f'Etudiants.delete_{MODEL_NAMES.get(ob)}'
    if not request.user.has_perm(permission):
        return render(request, 'Etudiants/403.html')

    config = {
        0: (Etudiant, 'cne',  'etudiants', "l'etudiant"),
        1: (Matiere,  'code', 'matieres',  'la matiere'),
    }
    if ob == 2:
        instance     = get_object_or_404(Note,
                           etudiant_id=pk, matiere_id=pk2)
        redir, label = 'notes', 'cette note'
    else:
        model, pk_field, redir, label = config[ob]
        instance = get_object_or_404(model, **{pk_field: pk})

    if request.method == 'POST':
        instance.delete()
        return redirect(redir)
    return render(request, 'Etudiants/delete_confirm.html',
                  {'objet': instance, 'type': label})

# ── AUTH ─────────────────────────────────────────────
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('etudiants')
    else:
        form = RegisterForm()
    return render(request, 'Etudiants/auth/register.html',
                  {'form': form})

def connexion(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('etudiants')
    else:
        form = AuthenticationForm()
    return render(request, 'Etudiants/auth/login.html',
                  {'form': form})

def deconnexion(request):
    logout(request)
    return redirect('connexion')

# ── TABLEAU DE BORD ADMIN ────────────────────────────
def est_admin(user):
    return (user.groups.filter(name='Administrateur').exists()
            or user.is_superuser)

@user_passes_test(est_admin)
def tableau_bord(request):
    return render(request, 'Etudiants/dashboard.html', {
        'nb_etudiants': Etudiant.objects.count(),
        'nb_matieres':  Matiere.objects.count(),
        'nb_notes':     Note.objects.count(),
    })