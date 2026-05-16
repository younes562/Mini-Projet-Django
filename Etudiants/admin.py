from django.contrib import admin
from .models import Etudiant, Matiere, Note

class NoteInline(admin.TabularInline):
    model = Note
    extra = 1

class EtudiantAdmin(admin.ModelAdmin):
    list_display = ('cne', 'nom', 'prenom', 'filiere')
    inlines      = [NoteInline]

admin.site.register(Etudiant, EtudiantAdmin)
admin.site.register(Matiere)
admin.site.register(Note)