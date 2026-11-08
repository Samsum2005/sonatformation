from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Administrateur, Formation, Inscription, Employe

# 1. Se connecter (Admin)
def admin_login(request):
    if request.method == 'POST':
        identifiant = request.POST.get('identifiant')
        mot_de_passe = request.POST.get('mot_de_passe')
        
        # verifierAdmin(identifiant, motDePasse)
        admin_user = Administrateur.objects.filter(
            identifiant=identifiant, 
            mot_de_passe=mot_de_passe
        ).first()
        
        if admin_user:
            request.session['admin_id'] = admin_user.id
            return redirect('admin_dashboard')
        else:
            messages.error(request, "Identifiant ou mot de passe incorrect.")
            
    return render(request, 'gestion/admin_login.html')

# 2. Tableau de bord de l'Administrateur (Gérer et Valider)
def admin_dashboard(request):
    if 'admin_id' not in request.session:
        return redirect('admin_login')
        
    # Option A: Ajouter une nouvelle formation officielle
    if request.method == 'POST':
        intitule = request.POST.get('intitule')
        date = request.POST.get('date')
        duree = request.POST.get('duree')
        
        Formation.objects.create(
            intitule=intitule,
            date=date,
            duree=duree,
            statut='Validée'
        )
        messages.success(request, "Formation ajoutée avec succès !")
        return redirect('admin_dashboard')

    formations_validees = Formation.objects.filter(statut='Validée')
    propositions_en_attente = Formation.objects.filter(statut='En attente de validation')
    inscriptions = Inscription.objects.all()

    context = {
        'formations': formations_validees,
        'propositions': propositions_en_attente,
        'inscriptions': inscriptions,
    }
    return render(request, 'gestion/admin_dashboard.html', context)

# 3. Option B: Valider une formation proposée par un Employé
def valider_formation(request, formation_id):
    if 'admin_id' not in request.session:
        return redirect('admin_login')
    formation = get_object_or_404(Formation, id=formation_id)
    formation.statut = 'Validée'
    formation.save()
    messages.success(request, "Formation validée et publiée !")
    return redirect('admin_dashboard')

# 4. Supprimer une formation
def supprimer_formation(request, formation_id):
    if 'admin_id' not in request.session:
        return redirect('admin_login')
    formation = get_object_or_404(Formation, id=formation_id)
    formation.delete()
    messages.success(request, "Formation supprimée.")
    return redirect('admin_dashboard')

# Modifier une formation existante
def modifier_formation(request, formation_id):
    if 'admin_id' not in request.session:
        return redirect('admin_login')
        
    formation = get_object_or_404(Formation, id=formation_id)
    
    if request.method == 'POST':
        formation.intitule = request.POST.get('intitule')
        formation.date = request.POST.get('date')
        formation.duree = request.POST.get('duree')
        formation.save()
        messages.success(request, "Formation modifiée avec succès !")
        return redirect('admin_dashboard')
        
    return render(request, 'gestion/modifier_formation.html', {'formation': formation})

# 5. Valider ou Annuler une inscription d'employé
def gerer_inscription(request, idInscription, action):
    if 'admin_id' not in request.session:
        return redirect('admin_login')
    inscription = get_object_or_404(Inscription, idInscription=idInscription)
    if action == 'confirmer':
        inscription.statut = 'Confirmée'
    elif action == 'annuler':
        inscription.statut = 'Annulée'
    inscription.save()
    return redirect('admin_dashboard')

def admin_logout(request):
    request.session.flush()
    return redirect('admin_login')

# --- ESPACE EMPLOYÉ ---

# 1. Connexion de l'employé
def employe_login(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        matricule = request.POST.get('matricule')
        
        employe = Employe.objects.filter(
            matricule=matricule,
            nom__iexact=nom,
            prenom__iexact=prenom
        ).first()
        
        if employe:
            request.session['employe_matricule'] = employe.matricule
            return redirect('employe_dashboard')
        else:
            messages.error(request, "Informations non validées. Vérifiez votre nom, prénom et matricule.")
            
    return render(request, 'gestion/employe_login.html')

# 2. Tableau de bord de l'employé (Consulter formations)
def employe_dashboard(request):
    matricule = request.session.get('employe_matricule')
    if not matricule:
        return redirect('employe_login')
        
    employe = get_object_or_404(Employe, matricule=matricule)
    formations_disponibles = Formation.objects.filter(statut='Validée')
    mes_inscriptions = Inscription.objects.filter(employe=employe)
    
    context = {
        'employe': employe,
        'formations': formations_disponibles,
        'mes_inscriptions': mes_inscriptions,
    }
    return render(request, 'gestion/employe_dashboard.html', context)

# 3. Option A : S'inscrire à une formation
def inscrire_formation(request, formation_id):
    matricule = request.session.get('employe_matricule')
    if not matricule:
        return redirect('employe_login')
        
    employe = get_object_or_404(Employe, matricule=matricule)
    formation = get_object_or_404(Formation, id=formation_id)
    
    deja_inscrit = Inscription.objects.filter(employe=employe, formation=formation).exists()
    if not deja_inscrit:
        Inscription.objects.create(
            employe=employe,
            formation=formation,
            statut='En attente'
        )
        messages.success(request, "Confirmation d'inscription (En attente).")
    else:
        messages.warning(request, "Vous êtes déjà inscrit à cette formation.")
        
    return redirect('employe_dashboard')

# 4. Option B : Proposer une nouvelle formation
def proposer_formation(request):
    matricule = request.session.get('employe_matricule')
    if not matricule:
        return redirect('employe_login')
        
    if request.method == 'POST':
        intitule = request.POST.get('intitule')
        duree = request.POST.get('duree')
        date = request.POST.get('date')
        
        Formation.objects.create(
            intitule=intitule,
            duree=duree,
            date=date,
            statut='En attente de validation'
        )
        messages.success(request, "Proposition transmise à l'administrateur !")
        
    return redirect('employe_dashboard')

# 5. Déconnexion de l'employé
def employe_logout(request):
    request.session.flush()
    return redirect('employe_login')
