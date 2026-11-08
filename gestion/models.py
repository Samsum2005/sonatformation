from django.db import models

class Departement(models.Model):
    idDepartement = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Employe(models.Model):
    matricule = models.IntegerField(primary_key=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    poste = models.CharField(max_length=100)
    departement = models.ForeignKey(Departement, on_delete=models.CASCADE, related_name='employes')

    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.matricule})"

class Administrateur(models.Model):
    identifiant = models.CharField(max_length=100, unique=True)
    mot_de_passe = models.CharField(max_length=100)

    def __str__(self):
        return self.identifiant

class Formation(models.Model):
    STATUT_CHOICES = [
        ('Validée', 'Validée'),
        ('En attente de validation', 'En attente de validation'),
    ]
    intitule = models.CharField(max_length=200)
    date = models.CharField(max_length=50)
    duree = models.CharField(max_length=50)
    statut = models.CharField(max_length=50, choices=STATUT_CHOICES, default='Validée')

    def __str__(self):
        return f"{self.intitule} ({self.statut})"

class Inscription(models.Model):
    STATUT_CHOICES = [
        ('En attente', 'En attente'),
        ('Confirmée', 'Confirmée'),
        ('Annulée', 'Annulée'),
    ]
    idInscription = models.AutoField(primary_key=True)
    dateInscription = models.DateField(auto_now_add=True)
    statut = models.CharField(max_length=50, choices=STATUT_CHOICES, default='En attente')
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE, related_name='inscriptions')
    formation = models.ForeignKey(Formation, on_delete=models.CASCADE, related_name='inscriptions')

    def __str__(self):
        return f"{self.employe} -> {self.formation.intitule} ({self.statut})"