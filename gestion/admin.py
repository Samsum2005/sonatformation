from django.contrib import admin
from .models import Departement, Employe, Administrateur, Formation, Inscription

admin.site.register(Departement)
admin.site.register(Employe)
admin.site.register(Administrateur)
admin.site.register(Formation)
admin.site.register(Inscription)