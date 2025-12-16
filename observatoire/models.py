#from datetime import datetime, timezone
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    is_president = models.BooleanField(default=False)
    is_superviseur = models.BooleanField(default=False)
    is_observateur = models.BooleanField(default=True)


class Region(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Région"
        verbose_name_plural = "Régions"


class Prefecture(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Préfecture"
        verbose_name_plural = "Préfectures"


class Commune(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Commune"
        verbose_name_plural = "Communes"



class Observateur(models.Model):
    id = models.CharField("ID", max_length=100, null=True)
    telephone = models.CharField("Téléphone", max_length=100, null=True)
    nom = models.CharField("NOM", max_length=100, null=True)
    prenom = models.CharField('Prénoms', max_length=250, null=True)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)
    prefecture = models.ForeignKey(Prefecture, on_delete=models.CASCADE,null=True, blank=True)
    commune = models.ForeignKey(Commune, on_delete=models.CASCADE,null=True, blank=True)
    photo_filename = models.FileField(upload_to="images", blank=True)

    class Meta:
        verbose_name = "Observateur"

    def __str__(self):
        return '{}: {}, {} '.format(self.prefecture, self.prenom, self.nom)

