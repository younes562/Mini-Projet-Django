from django.urls import path
from . import views

urlpatterns = [
    # Listes
    path('',          views.liste_etudiants, name='etudiants'),
    path('matieres/', views.liste_matieres,  name='matieres'),
    path('notes/',    views.liste_notes,     name='notes'),

    # Ajout
    path('etudiant/ajouter/',  views.ajouter_etudiant, name='ajouter_etudiant'),
    path('matiere/ajouter/',   views.ajouter_matiere,  name='ajouter_matiere'),
    path('note/ajouter/',      views.ajouter_note,     name='ajouter_note'),

    # Update + Delete generiques
    # ob=0→Etudiant | ob=1→Matiere | ob=2→Note
    # pk2='0' si cle simple | pk2=matiere_id si Note
    path('update/<int:ob>/<str:pk>/<str:pk2>/',
         views.update, name='update'),
    path('delete/<int:ob>/<str:pk>/<str:pk2>/',
         views.delete, name='delete'),

    path('register/',  views.register,    name='register'),
    path('login/',     views.connexion,   name='connexion'),
    path('logout/',    views.deconnexion, name='deconnexion'),
    path('dashboard/', views.tableau_bord, name='dashboard'),
]