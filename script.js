
function handleSubmit() {
  const nom       = document.getElementById('nom').value.trim();
  const matricule = document.getElementById('matricule').value.trim();
  const errorMsg  = document.getElementById('errorMsg');
  const btn       = document.getElementById('btnInscrire');
  const btnLabel  = btn.querySelector('span');

  // Validation
  if (!nom || !matricule) {
    showError('Veuillez remplir tous les champs.');
    return;
  }

  if (!/^\d+$/.test(matricule)) {
    showError('Le matricule doit contenir uniquement des chiffres.');
    return;
  }

  hideError();

  // État de chargement
  btnLabel.textContent = 'Connexion...';
  btn.disabled = true;

  // Simulation vérification (remplacer par fetch vers le backend)
  setTimeout(() => {
    btn.disabled = false;
    btnLabel.textContent = "S'inscrire";

    showToast('✓ Connexion réussie — Redirection...');

    setTimeout(() => {
      window.location.href = 'dashboard.html';
    }, 1800);
  }, 1200);
}

// Afficher un message d'erreur
function showError(msg) {
  const errorMsg = document.getElementById('errorMsg');
  errorMsg.textContent = msg;
  errorMsg.style.display = 'block';
}

// Cacher le message d'erreur
function hideError() {
  document.getElementById('errorMsg').style.display = 'none';
}

// Afficher le toast
function showToast(msg) {
  const toast = document.getElementById('toast');
  toast.textContent = msg;
  toast.classList.add('show');
}

// Soumission avec la touche Entrée
document.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') handleSubmit();
});

// Cacher l'erreur quand l'utilisateur retape
document.addEventListener('DOMContentLoaded', () => {
  ['nom', 'matricule'].forEach(id => {
    document.getElementById(id).addEventListener('input', hideError);
  });
});