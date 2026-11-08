// ========== 1. Menu latéral : changer l'élément actif ==========
const menuItems = document.querySelectorAll('.menu .menu-item');

menuItems.forEach(item => {
  item.addEventListener('click', e => {
    const href = item.getAttribute('href');
    if (item.classList.contains('logout') || (href && href !== '#' && !href.startsWith('#'))) {
      return;
    }
    if (href === '#') {
      e.preventDefault();
    }
    menuItems.forEach(i => i.classList.remove('active'));
    item.classList.add('active');
  });
});

// ========== 2. Animation des compteurs ==========
document.querySelectorAll('.count').forEach(el => {
  const target = parseInt(el.dataset.target, 10);
  if (isNaN(target)) return;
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
  if (!searchInput) return;
  const text = searchInput.value.trim().toLowerCase();
  const cat = categorySelect ? categorySelect.value : 'all';
  let visible = 0;

  cards.forEach(card => {
    const titleEl = card.querySelector('h4');
    const title = titleEl ? titleEl.textContent.toLowerCase() : '';
    const matchText = title.includes(text);
    const matchCat = cat === 'all' || card.dataset.cat === cat;
    const show = matchText && matchCat;
    card.style.display = show ? '' : 'none';
    if (show) visible++;
  });

  if (noResult) {
    noResult.style.display = visible === 0 ? 'block' : 'none';
  }
}

if (searchInput) searchInput.addEventListener('input', filterCards);
if (categorySelect) categorySelect.addEventListener('change', filterCards);

// ========== 4. Cloche de notification ==========
const bell = document.querySelector('.bell');
if (bell) {
  bell.addEventListener('click', function () {
    const dot = this.querySelector('.dot');
    if (dot) dot.remove();
  });
}
