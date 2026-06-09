// ── AUTO-DISMISS MESSAGES ────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  const msgs = document.querySelectorAll('.message');
  msgs.forEach(msg => {
    setTimeout(() => {
      msg.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
      msg.style.opacity = '0';
      msg.style.transform = 'translateX(20px)';
      setTimeout(() => msg.remove(), 400);
    }, 4000);
  });
});

// ── PRODUCT QUANTITY SELECTOR (detail page) ──────────
function initQtySelector() {
  const qtyValue = document.getElementById('qty-value');
  const qtyHidden = document.getElementById('qty-hidden');
  const decreaseBtn = document.getElementById('qty-decrease');
  const increaseBtn = document.getElementById('qty-increase');
  const maxStock = parseInt(document.getElementById('max-stock')?.value || '99');

  if (!qtyValue) return;

  decreaseBtn?.addEventListener('click', () => {
    let current = parseInt(qtyValue.textContent);
    if (current > 1) {
      current--;
      qtyValue.textContent = current;
      if (qtyHidden) qtyHidden.value = current;
    }
  });

  increaseBtn?.addEventListener('click', () => {
    let current = parseInt(qtyValue.textContent);
    if (current < maxStock) {
      current++;
      qtyValue.textContent = current;
      if (qtyHidden) qtyHidden.value = current;
    }
  });
}

// ── SIDEBAR FILTER FORM AUTO-SUBMIT ──────────────────
function initFilters() {
  const priceForm = document.getElementById('filter-form');
  if (priceForm) {
    const selects = priceForm.querySelectorAll('select, input[type="checkbox"]');
    selects.forEach(el => el.addEventListener('change', () => priceForm.submit()));
  }
}

// ── SORT SELECT ───────────────────────────────────────
function initSort() {
  const sortSelect = document.getElementById('sort-select');
  if (sortSelect) {
    sortSelect.addEventListener('change', () => {
      const url = new URL(window.location.href);
      url.searchParams.set('sort', sortSelect.value);
      window.location.href = url.toString();
    });
  }
}

// ── STICKY NAVBAR SHADOW ──────────────────────────────
function initNavbar() {
  const navbar = document.querySelector('.navbar');
  if (!navbar) return;
  window.addEventListener('scroll', () => {
    if (window.scrollY > 10) {
      navbar.style.boxShadow = '0 4px 24px rgba(0,0,0,0.08)';
    } else {
      navbar.style.boxShadow = 'none';
    }
  });
}

// ── CART ITEM COUNT ANIMATION ─────────────────────────
function pulseCartBadge() {
  const badge = document.querySelector('.cart-badge');
  if (badge) {
    badge.classList.add('pulse');
    setTimeout(() => badge.classList.remove('pulse'), 600);
  }
}

// ── PRODUCT IMAGE ZOOM (detail) ───────────────────────
function initImageZoom() {
  const img = document.querySelector('.product-detail-image img');
  if (!img) return;
  img.addEventListener('mouseenter', () => {
    img.style.transform = 'scale(1.04)';
    img.style.transition = 'transform 0.4s ease';
  });
  img.addEventListener('mouseleave', () => {
    img.style.transform = 'scale(1)';
  });
}

// ── CHECKOUT PAYMENT HIGHLIGHT ────────────────────────
function initPaymentOptions() {
  const options = document.querySelectorAll('.payment-option');
  options.forEach(opt => {
    const radio = opt.querySelector('input[type="radio"]');
    if (radio?.checked) opt.style.borderColor = 'var(--accent)';
    radio?.addEventListener('change', () => {
      options.forEach(o => o.style.borderColor = '');
      if (radio.checked) opt.style.borderColor = 'var(--accent)';
    });
    opt.addEventListener('click', () => {
      if (radio) {
        radio.checked = true;
        options.forEach(o => o.style.borderColor = '');
        opt.style.borderColor = 'var(--accent)';
      }
    });
  });
}

// ── SEARCH KEYBOARD SHORTCUT (/) ─────────────────────
function initSearchShortcut() {
  document.addEventListener('keydown', (e) => {
    if (e.key === '/' && document.activeElement.tagName !== 'INPUT') {
      e.preventDefault();
      const searchInput = document.querySelector('.nav-search input');
      searchInput?.focus();
    }
  });
}

// ── BACK TO TOP ───────────────────────────────────────
function initBackToTop() {
  const btn = document.getElementById('back-to-top');
  if (!btn) return;
  window.addEventListener('scroll', () => {
    btn.style.display = window.scrollY > 400 ? 'flex' : 'none';
  });
  btn.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
}

// ── INIT ALL ──────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  initQtySelector();
  initFilters();
  initSort();
  initNavbar();
  initImageZoom();
  initPaymentOptions();
  initSearchShortcut();
  initBackToTop();
});
