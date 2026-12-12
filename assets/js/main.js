/* Les Merveilles de Chine — interactions */
(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  /* Header : passe en fond plein au défilement */
  const header = $('.site-header');
  const mobileBar = $('.mobile-bar');
  const onScroll = () => {
    const y = window.scrollY;
    if (header && !header.classList.contains('site-header--solid')) header.classList.toggle('is-solid', y > 40);
    if (mobileBar) mobileBar.classList.toggle('is-visible', y > window.innerHeight * 0.5);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Menu mobile */
  const toggle = $('.menu-toggle');
  const nav = $('#nav');
  if (toggle && nav) {
    const setOpen = (open) => {
      nav.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
      header.classList.toggle('is-solid', open || window.scrollY > 40);
    };
    toggle.addEventListener('click', () => setOpen(!nav.classList.contains('is-open')));
    $$('a', nav).forEach((a) => a.addEventListener('click', () => setOpen(false)));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setOpen(false); });
  }

  /* Apparition au défilement */
  const reveals = $$('.reveal');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach((el) => io.observe(el));
  } else reveals.forEach((el) => el.classList.add('is-in'));

  /* Horaires : ouvert / fermé (heure de Paris) */
  const SLOTS = [[705, 870], [1110, 1350]]; // 11h45–14h30, 18h30–22h30
  const DAYS = ['dimanche', 'lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi'];
  const fmt = (m) => `${Math.floor(m / 60)}h${String(m % 60).padStart(2, '0')}`;
  const paris = () => {
    const p = new Intl.DateTimeFormat('fr-FR', { timeZone: 'Europe/Paris', weekday: 'long', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date());
    const get = (t) => p.find((x) => x.type === t).value;
    return { day: DAYS.indexOf(get('weekday').toLowerCase()), min: +get('hour') * 60 + +get('minute') };
  };
  const status = () => {
    const { day, min } = paris();
    const openDay = (d) => d !== 1;
    if (openDay(day)) {
      for (const [a, b] of SLOTS) if (min >= a && min < b) return { open: true, text: `Ouvert · jusqu'à ${fmt(b)}` };
      for (const [a] of SLOTS) if (min < a) return { open: false, text: `Fermé · ouvre à ${fmt(a)}` };
    }
    for (let i = 1; i <= 7; i++) {
      const d = (day + i) % 7;
      if (openDay(d)) return { open: false, text: `Fermé · ouvre ${i === 1 ? 'demain' : DAYS[d]} à ${fmt(SLOTS[0][0])}` };
    }
  };
  try {
    const s = status();
    $$('[data-status]').forEach((el) => {
      el.classList.add(s.open ? 'is-open' : 'is-closed');
      const t = $('.status__text', el); if (t) t.textContent = s.text;
    });
    const today = paris().day;
    $$('.hours tr[data-day]').forEach((tr) => { if (tr.dataset.day.split(',').includes(String(today))) tr.classList.add('is-today'); });
  } catch (_) { /* navigateurs sans Intl : on garde l'affichage statique */ }

  /* Google Maps : rien n'est chargé avant l'accord explicite du visiteur */
  const CONSENT_KEY = 'mdc-consent-google-maps';
  const store = {
    get() { try { return localStorage.getItem(CONSENT_KEY); } catch (_) { return null; } },
    set(v) { try { v ? localStorage.setItem(CONSENT_KEY, v) : localStorage.removeItem(CONSENT_KEY); } catch (_) {} },
  };
  const loadMap = (box) => {
    if (box.querySelector('iframe')) return;
    const f = document.createElement('iframe');
    f.title = "Plan d'accès, Les Merveilles de Chine à Villecresnes";
    f.loading = 'lazy';
    f.referrerPolicy = 'no-referrer-when-downgrade';
    f.src = box.dataset.src;
    box.querySelector('.map__consent')?.setAttribute('hidden', '');
    box.appendChild(f);
  };
  $$('[data-map]').forEach((box) => {
    if (store.get() === 'granted') loadMap(box);
    $('[data-map-accept]', box)?.addEventListener('click', () => { store.set('granted'); loadMap(box); });
  });
  $$('[data-consent-reset]').forEach((b) => b.addEventListener('click', () => {
    store.set(null);
    alert("Votre accord pour Google Maps a été retiré. Le plan ne sera plus chargé.");
    location.reload();
  }));

  /* Année du pied de page */
  $$('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

  /* ---------- Page Carte ---------- */
  const chips = $$('.carte-nav__chips a');
  if (chips.length) {
    const sections = chips.map((a) => $(a.getAttribute('href'))).filter(Boolean);
    const setActive = (id) => {
      chips.forEach((a) => {
        const on = a.getAttribute('href') === `#${id}`;
        a.classList.toggle('is-active', on);
        if (on) { a.setAttribute('aria-current', 'true'); a.scrollIntoView({ block: 'nearest', inline: 'nearest' }); }
        else a.removeAttribute('aria-current');
      });
    };
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) setActive(e.target.id); });
    }, { rootMargin: '-35% 0px -60% 0px' });
    sections.forEach((s) => spy.observe(s));
  }

  const search = $('#search');
  if (search) {
    const rows = $$('.dish-row');
    const norm = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
    rows.forEach((r) => { r.dataset.q = norm(r.textContent); });
    const empty = $('.no-result');
    const live = $('#search-status');
    search.addEventListener('input', () => {
      const q = norm(search.value.trim());
      let shown = 0;
      rows.forEach((r) => { const ok = !q || r.dataset.q.includes(q); r.hidden = !ok; if (ok) shown++; });
      $$('.carte-section[data-filterable]').forEach((s) => { s.hidden = q && !$$('.dish-row:not([hidden])', s).length; });
      $$('[data-hide-on-search]').forEach((s) => { s.hidden = !!q; });
      if (empty) empty.hidden = !(q && shown === 0);
      if (live) live.textContent = q ? `${shown} plat${shown > 1 ? 's' : ''} trouvé${shown > 1 ? 's' : ''}` : '';
    });
  }
})();
