// ========== 1. Menu latéral : changer l'élément actif ==========
const menuItems = document.querySelectorAll('.menu .menu-item');

menuItems.forEach(item => {
  item.addEventListener('click', e => {
    e.preventDefault();
    menuItems.forEach(i => i.classList.remove('active'));
    item.classList.add('active');
  });
});

// ========== 2. Animation des compteurs ==========
document.querySelectorAll('.count').forEach(el => {
  const target = parseInt(el.dataset.target, 10);
  const pad = parseInt(el.dataset.pad || '0', 10);
  const duration = 900;
  const start = performance.now();

  function update(now) {
    const progress = Math.min((now - start) / duration, 1);
    const value = Math.round(progress * target);
    el.textContent = String(value).padStart(pad, '0');
    if (progress < 1) requestAnimationFrame(update);
  }
  requestAnimationFrame(update);
});

// ========== 3. Recherche + filtre par catégorie ==========
const searchInput = document.getElementById('searchInput');
const categorySelect = document.getElementById('categorySelect');
const cards = document.querySelectorAll('#cards .card');
const noResult = document.getElementById('noResult');

function filterCards() {
  const text = searchInput.value.trim().toLowerCase();
  const cat = categorySelect.value;
  let visible = 0;

  cards.forEach(card => {
    const title = card.querySelector('h4').textContent.toLowerCase();
    const matchText = title.includes(text);
    const matchCat = cat === 'all' || card.dataset.cat === cat;
    const show = matchText && matchCat;
    card.style.display = show ? '' : 'none';
    if (show) visible++;
  });

  noResult.style.display = visible === 0 ? 'block' : 'none';
}

searchInput.addEventListener('input', filterCards);
categorySelect.addEventListener('change', filterCards);

// ========== 4. Cloche de notification ==========
document.querySelector('.bell').addEventListener('click', function () {
  const dot = this.querySelector('.dot');
  if (dot) dot.remove();
  alert('Vous avez 2 demandes en cours de validation.');
});

// ========== 5. Détails d'une formation ==========
document.querySelectorAll('.details').forEach(link => {
  link.addEventListener('click', e => {
    e.preventDefault();
    const card = link.closest('.card');
    alert('Formation : ' + card.querySelector('h4').textContent);
  });
});
