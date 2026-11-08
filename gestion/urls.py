from django.urls import path
from . import views

urlpatterns = [
    # Routes Administrateur
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('valider-formation/<int:formation_id>/', views.valider_formation, name='valider_formation'),
    path('supprimer-formation/<int:formation_id>/', views.supprimer_formation, name='supprimer_formation'),
    path('gerer-inscription/<int:idInscription>/<str:action>/', views.gerer_inscription, name='gerer_inscription'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),
    path('modifier-formation/<int:formation_id>/', views.modifier_formation, name='modifier_formation'),
    # Routes Employé
    path('', views.employe_login, name='employe_login'),
    path('employe-dashboard/', views.employe_dashboard, name='employe_dashboard'),
    path('inscrire/<int:formation_id>/', views.inscrire_formation, name='inscrire_formation'),
    path('proposer-formation/', views.proposer_formation, name='proposer_formation'),
    path('employe-logout/', views.employe_logout, name='employe_logout'),
]