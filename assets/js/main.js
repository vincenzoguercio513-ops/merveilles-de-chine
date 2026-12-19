/* Les Merveilles de Chine : interactions du site */
(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  /* Menu mobile */
  const burger = $('.burger');
  const nav = $('#nav');
  if (burger && nav) {
    const setOpen = (open) => {
      nav.classList.toggle('is-open', open);
      burger.setAttribute('aria-expanded', String(open));
      burger.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    };
    burger.addEventListener('click', () => setOpen(!nav.classList.contains('is-open')));
    $$('a', nav).forEach((a) => a.addEventListener('click', () => setOpen(false)));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setOpen(false); });
  }

  /* En-tête : transparent sur l'image, vert jade dès qu'on défile */
  const head = $('.header');
  if (head) {
    const solid = () => head.classList.toggle('is-solid', scrollY > 40 || (nav && nav.classList.contains('is-open')));
    solid(); addEventListener('scroll', solid, { passive: true });
    burger && burger.addEventListener('click', solid);
  }

  /* Roue des plats : un clic sur un nom affiche le plat ; défilement automatique sauf si le visiteur interagit */
  $$('[data-wheel]').forEach((wheel) => {
    const tabs = $$('.wheel__names button', wheel);
    const imgs = $$('.wheel__plate img', wheel);
    const items = $$('.wheel__item', wheel);
    let cur = 0, timer = null;
    const show = (i) => {
      cur = (i + tabs.length) % tabs.length;
      tabs.forEach((t, n) => t.setAttribute('aria-selected', String(n === cur)));
      imgs.forEach((im, n) => { im.hidden = n !== cur; });
      items.forEach((it, n) => { it.hidden = n !== cur; });
    };
    const stop = () => { clearInterval(timer); timer = null; };
    tabs.forEach((t, n) => t.addEventListener('click', () => show(n)));
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches && 'IntersectionObserver' in window) {
      let visible = false, hover = false;
      const ring = $('.wheel__ring', wheel) || wheel;
      const sync = () => {
        if (visible && !hover) { if (!timer) timer = setInterval(() => show(cur + 1), 3500); }
        else stop();
      };
      ring.addEventListener('pointerenter', (ev) => { if (ev.pointerType === 'mouse') { hover = true; sync(); } });
      ring.addEventListener('pointerleave', (ev) => { if (ev.pointerType === 'mouse') { hover = false; sync(); } });
      ring.addEventListener('focusin', () => { hover = true; sync(); });
      ring.addEventListener('focusout', () => { hover = false; sync(); });
      new IntersectionObserver(([en]) => { visible = en.isIntersecting; sync(); }, { threshold: 0.3 }).observe(wheel);
    }
  });

  /* Photos qui bougent au défilement */
  const movers = [...$$('.collage'), ...$$('.dish__media')];
  if (movers.length && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    let ticking = false;
    const update = () => {
      ticking = false;
      const vh = innerHeight;
      movers.forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.bottom < -100 || r.top > vh + 100) return;
        const t = Math.max(-1, Math.min(1, ((r.top + r.height / 2) - vh / 2) / (vh / 2 + r.height / 2) * -1));
        el.style.setProperty(el.classList.contains('collage') ? '--t' : '--py', t.toFixed(3));
      });
    };
    const req = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
    update(); addEventListener('scroll', req, { passive: true }); addEventListener('resize', req);
  }

  /* Apparition douce */
  const reveals = $$('.reveal');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -6% 0px' });
    reveals.forEach((el) => io.observe(el));
  } else reveals.forEach((el) => el.classList.add('is-in'));

  /* Ouvert ou fermé, à l'heure de Paris */
  const SLOTS = [[705, 870], [1110, 1350]]; // 11h45 à 14h30, 18h30 à 22h30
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
      for (const [a, b] of SLOTS) if (min >= a && min < b) return { open: true, text: `Ouvert en ce moment, jusqu'à ${fmt(b)}` };
      for (const [a] of SLOTS) if (min < a) return { open: false, text: `Fermé pour l'instant, ouverture à ${fmt(a)}` };
    }
    for (let i = 1; i <= 7; i++) {
      const d = (day + i) % 7;
      if (openDay(d)) return { open: false, text: `Fermé, réouverture ${i === 1 ? 'demain' : DAYS[d]} à ${fmt(SLOTS[0][0])}` };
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
  } catch (_) { /* affichage statique conservé */ }

  /* Google Maps : rien n'est chargé avant l'accord du visiteur */
  /* L'accord n'est jamais mémorisé : à chaque visite, le plan reste masqué jusqu'au clic.
     On efface aussi l'ancien accord enregistré par une version précédente du site. */
  try { localStorage.removeItem('mdc-consent-google-maps'); } catch (_) {}
  const loadMap = (box) => {
    if ($('iframe', box)) return;
    const f = document.createElement('iframe');
    f.title = "Plan d'accès des Merveilles de Chine à Villecresnes";
    f.referrerPolicy = 'no-referrer';
    f.src = box.dataset.src;
    $('.map__consent', box)?.setAttribute('hidden', '');
    box.appendChild(f);
  };
  $$('[data-map]').forEach((box) => {
    $('[data-map-accept]', box)?.addEventListener('click', () => loadMap(box));
  });
  $$('[data-consent-reset]').forEach((b) => b.addEventListener('click', () => {
    alert("Aucun accord n'est conservé : le plan Google Maps ne se charge que si vous cliquez sur « Accepter et afficher le plan », et seulement pour la page en cours.");
    location.reload();
  }));

  $$('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

  /* Carte : onglet actif selon la rubrique visible */
  const tabs = $$('.tabs a');
  if (tabs.length) {
    const setActive = (id) => tabs.forEach((a) => {
      const on = a.getAttribute('href') === `#${id}`;
      a.classList.toggle('is-active', on);
      if (on) { a.setAttribute('aria-current', 'true'); a.scrollIntoView({ block: 'nearest', inline: 'nearest' }); }
      else a.removeAttribute('aria-current');
    });
    const spy = new IntersectionObserver((entries) => entries.forEach((e) => { if (e.isIntersecting) setActive(e.target.id); }), { rootMargin: '-30% 0px -65% 0px' });
    tabs.map((a) => $(a.getAttribute('href'))).filter(Boolean).forEach((s) => spy.observe(s));
  }

  /* Carte : recherche par nom ou par numéro */
  const search = $('#search');
  if (search) {
    const rows = $$('.row');
    const norm = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
    rows.forEach((r) => { r.dataset.q = ` ${norm(r.textContent)}`; });
    const empty = $('.empty');
    const live = $('#search-status');
    search.addEventListener('input', () => {
      const q = norm(search.value.trim());
      let shown = 0;
      rows.forEach((r) => {
        const code = norm(r.dataset.code || '');
        const ok = !q || code === q || r.dataset.q.includes(q);
        r.hidden = !ok; if (ok) shown++;
      });
      $$('.carte-section[data-filterable]').forEach((s) => { s.hidden = !!q && !$$('.row:not([hidden])', s).length; });
      $$('[data-hide-on-search]').forEach((s) => { s.hidden = !!q; });
      if (empty) empty.hidden = !(q && shown === 0);
      if (live) live.textContent = q ? `${shown} plat${shown > 1 ? 's' : ''} trouvé${shown > 1 ? 's' : ''}` : '';
    });
  }
})();
