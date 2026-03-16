from django.db import models

# Create your models here.
class Enseignant(models.Model):
    Nom = models.CharField(max_length=100)
    specialite = models.CharField(max_length=300)

    def _str_(self):
        return self.Nom
    
class Cours(models.Model):
    titre = models.CharField(max_length=200)
    description = models.CharField()
    credit = models.IntegerField()
    enseignant = models.ForeignKey(Enseignant, on_delete=models.CASCADE)

    def _str_(self):
        return self.titre
    
