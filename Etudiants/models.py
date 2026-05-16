from django.db import models


class Etudiant(models.Model):
    cne      = models.CharField(max_length=15, primary_key=True)
    nom      = models.CharField(max_length=100)
    prenom   = models.CharField(max_length=100)
    filiere  = models.CharField(max_length=50)
    email    = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.cne})"

class Matiere(models.Model):
    code        = models.CharField(max_length=10, primary_key=True)
    nom         = models.CharField(max_length=100)
    coefficient = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.nom} ({self.code})"

class Note(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE,
                                  related_name='notes')
    matiere  = models.ForeignKey(Matiere, on_delete=models.CASCADE)
    valeur   = models.FloatField()
    semestre = models.CharField(max_length=5)  # ex: 'S1', 'S2'

    class Meta:
        unique_together = ('etudiant', 'matiere', 'semestre')