(() => {
 'use strict';
 const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => Array.from(el.querySelectorAll(s));
 const root = document.body.dataset.root, route = document.body.dataset.route, rooms = window.rooms;
 const file = location.protocol === 'file:' && !window.portable;
 const live = !window.portable && ['boltonbathroomfitters.uk', 'www.boltonbathroomfitters.uk'].includes(location.hostname);
 const asset = s => window.asset ? window.asset(s) : root + s;
 const url = s => root + s + (file ? 'index.html' : '');
 const room = id => rooms.find(r => r.id === id);
 const calm = matchMedia('(prefers-reduced-motion: reduce)');
 const wa = text => 'https://wa.me/447707768330?text=' + encodeURIComponent(text);
 if (file) $$('a[href]').forEach(a => { const h = a.getAttribute('href'); if (/^\.\.?\//.test(h)) a.setAttribute('href', h.replace(/\/(?=[?#]|$)/, '/index.html')); });

 // One event source. Nothing is emitted away from the live hostname.
 const track = (event, params = {}) => { if (live) (window.dataLayer = window.dataLayer || []).push({event, page_type: route, ...params}); };
 document.addEventListener('click', e => {
  const a = e.target.closest('a'); if (!a) return;
  if (a.protocol === 'tel:') track('phone_click');
  if (a.hostname === 'wa.me') track('whatsapp_click');
  if (a.protocol === 'mailto:') track('email_click');
 });

 // Google tags load only on the live site, and only after a yes.
 const box = $('.consent'), again = $('#cookies'), gtm = document.body.dataset.gtm;
 const remember = v => { try { if (v) localStorage.setItem('cookie-choice', v); return localStorage.getItem('cookie-choice'); } catch { return null; } };
 const tags = () => {
  if ($('#gtm')) return;
  window.dataLayer = window.dataLayer || []; dataLayer.push({'gtm.start': Date.now(), event: 'gtm.js'});
  const s = document.createElement('script'); s.id = 'gtm'; s.async = true; s.src = 'https://www.googletagmanager.com/gtm.js?id=' + gtm; document.head.append(s);
 };
 if (live && gtm) {
  const answer = remember();
  if (answer === 'yes') tags(); else if (answer !== 'no') box.hidden = false;
  again.hidden = false; again.onclick = () => { box.hidden = false; $('button', box).focus(); };
  $$('[data-consent]').forEach(b => b.onclick = () => {
   const had = !!$('#gtm'), v = b.dataset.consent; remember(v); box.hidden = true;
   if (v === 'yes') tags(); else if (had) location.reload();
  });
 }

 const menu = $('.menu'), nav = $('#nav');
 if (menu) {
  const set = open => { menu.setAttribute('aria-expanded', String(open)); nav.classList.toggle('open', open); };
  menu.onclick = () => set(menu.getAttribute('aria-expanded') !== 'true');
  document.addEventListener('click', e => { if (!e.target.closest('.menu')) set(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { set(false); menu.focus(); } });
  document.addEventListener('focusin', e => { if (!e.target.closest('header')) set(false); });
 }

 // Old ad sitelinks. The homepage has real ids for these; other pages fall back to the nearest match.
 const old = {quick: '.facts', quality: '.adrian,.said', best: '.some,.gallery', freeQ: '#quote,.closing', quote: '#quote,.closing'};
 const oldHash = () => { const h = location.hash.slice(1); if (Object.hasOwn(old, h) && !document.getElementById(h)) $(old[h])?.scrollIntoView(); };
 addEventListener('hashchange', oldHash);

 function swipe(el, move) {
  let x, y;
  el.addEventListener('touchstart', e => { x = e.touches[0].clientX; y = e.touches[0].clientY; }, {passive: true});
  el.addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - x, dy = e.changedTouches[0].clientY - y; if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5) move(dx < 0 ? 1 : -1); }, {passive: true});
 }

 // Homepage comparison: both photos stay on screen, the buttons change the room.
 const heroPair = $('#pair');
 if (heroPair) {
  const buttons = $$('[data-case]'), halves = [$('.was', heroPair), $('.now', heroPair)];
  let turn = 0;
  const load = src => new Promise(done => { const i = new Image(); i.onload = i.onerror = done; i.src = src; });
  async function choose(b) {
   const mine = ++turn, r = rooms[+b.dataset.case], set = r.pair.map(j => r.photos[j]);
   buttons.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
   await Promise.all(set.map(p => load(asset(p.mid))));
   if (mine !== turn) return;
   halves.forEach((a, n) => {
    const p = set[n], img = $('img', a);
    if (n && !calm.matches) { const ghost = img.cloneNode(); ghost.alt = ''; ghost.className = 'ghost'; ghost.removeAttribute('fetchpriority'); a.prepend(ghost); img.animate([{clipPath: 'inset(0 100% 0 0)'}, {clipPath: 'inset(0 0 0 0)'}], {duration: 650, easing: 'cubic-bezier(.16,1,.3,1)'}).onfinish = () => ghost.remove(); setTimeout(() => ghost.remove(), 900); }
    img.removeAttribute('srcset'); img.src = asset(p.mid); img.alt = p.alt;
    a.href = root + p.src; a.dataset.room = r.id; a.dataset.photo = r.pair[n]; $('b', a).textContent = p.stage;
   });
   $('#picked strong').textContent = r.name; $('#picked span').textContent = r.area + ', ' + r.days;
   track('project_compare', {project_id: r.id});
  }
  const step = n => { const at = buttons.findIndex(b => b.getAttribute('aria-pressed') === 'true'); choose(buttons[(at + n + buttons.length) % buttons.length]); };
  buttons.forEach(b => b.onclick = () => choose(b));
  swipe(heroPair, step);
 }

 const viewer = $('#viewer'), photo = $('#photo');
 let open = rooms[0], at = 0;
 const show = () => {
  const p = open.photos[at];
  photo.src = asset(p.src); photo.alt = p.alt;
  $('#vtitle').textContent = open.name + ', ' + open.area;
  $('#caption').textContent = p.stage + '. Photo ' + (at + 1) + ' of ' + open.photos.length;
  $('#discuss').href = url('contact/') + '?room=' + open.id + '#quote';
 };
 const move = n => { at = (at + n + open.photos.length) % open.photos.length; show(); };
 document.addEventListener('click', e => {
  const a = e.target.closest('a[data-room]');
  if (!a || e.ctrlKey || e.metaKey || e.shiftKey || !viewer.showModal) return;
  e.preventDefault(); open = room(a.dataset.room); at = +a.dataset.photo; show();
  viewer.showModal(); document.body.classList.add('locked'); track('project_open', {project_id: open.id});
 });
 $$('[data-nav]').forEach(b => b.onclick = () => move(+b.dataset.nav));
 $('[data-close]').onclick = () => viewer.close();
 viewer.addEventListener('close', () => document.body.classList.remove('locked'));
 viewer.addEventListener('click', e => { if (e.target === viewer) viewer.close(); });
 viewer.addEventListener('keydown', e => { if (e.key === 'ArrowRight') move(1); if (e.key === 'ArrowLeft') move(-1); });
 swipe($('.stage'), move);

 if ($('.filters')) {
  const buttons = $$('[data-filter]'), area = $('.filters select'), cards = $$('.gallery .room'), reset = $('.reset');
  let kind = 'All rooms';
  const filter = () => {
   let n = 0;
   for (const c of cards) { c.hidden = !((kind === 'All rooms' || c.dataset.kind === kind) && (area.value === 'All areas' || c.dataset.place === area.value)); if (!c.hidden) n++; }
   buttons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.filter === kind)));
   $('.total').textContent = n ? n + (n === 1 ? ' room' : ' rooms') : 'Nothing matches both of those yet. Try another area or room type.';
   reset.hidden = kind === 'All rooms' && area.value === 'All areas';
  };
  buttons.forEach(b => b.onclick = () => { kind = b.dataset.filter; filter(); });
  area.onchange = filter;
  reset.onclick = () => { kind = 'All rooms'; area.selectedIndex = 0; filter(); buttons[0].focus(); };
  filter();
 }

 // Room finder. Matches are hand-picked real jobs, never a feasibility or price estimate.
 const change = [
  {say: 'swap the bath for a shower', rooms: ['bathroom-marble-walls-bolton', 'bathroom-grey-tiles-bolton'], check: 'Where the tray, screen and waste would sit once the bath is out.', service: 2},
  {say: 'add more storage', rooms: ['ensuite-westhoughton', 'bathroom-walk-in-shower-salford'], bath: ['bathroom-wall-panels-bolton', 'bathroom-bromley-cross'], check: 'How far drawers and cabinet doors open before they hit something.', service: 0},
  {say: 'have less to clean', rooms: ['bathroom-wall-panels-bolton', 'bathroom-grey-tiles-bolton'], bath: ['bathroom-wall-panels-bolton', 'bathroom-olive-westhoughton'], check: 'Whether panels or larger tiles would suit your walls.', service: 0},
  {say: 'get more space in a small room', rooms: ['cloakroom-toilet-westhoughton', 'cloakroom-grey-walkden'], bath: ['bathroom-wall-panels-bolton', 'bathroom-bromley-cross'], check: 'The door swing, the depth of the basin and the space around the toilet.', service: 3},
  {say: 'change the whole look', rooms: ['bathroom-olive-westhoughton', 'bathroom-copper-walkden'], check: 'The state of the walls and floor behind the old finish.', service: 1}];
 const stay = [
  {say: 'Nothing has to stay.', check: 'What the pipework allows once the room is empty.'},
  {say: 'I’d like to keep the layout.', check: 'That the new fittings line up with the pipes you’ve got.'},
  {say: 'I’d like to keep the wall tiles.', check: 'Whether the old tiles are sound enough to stay.'},
  {say: 'I’d like to keep the bath.', check: 'Whether the bath can stay put while we work around it.'}];
 const only = [
  {say: 'It’s the only toilet in the house.', check: 'How we’ll refit your toilet each evening.'},
  {say: 'There’s another toilet in the house.', check: 'Where the skip can go and how we’ll get in and out.'}];
 const matched = (c, s) => (s === 3 && change[c].bath || change[c].rooms).map(room);
 const planText = (c, s, o) => 'I’d like to ' + change[c].say + '. ' + stay[s].say + ' ' + only[o].say + ' I liked “' + matched(c, s).map(r => r.name + '” in ' + r.area).join(' and “') + '.';
 const plannerForm = $('#planner');
 if (plannerForm) {
  $('#match').hidden = false;
  const keepBath = $('input[name=stay][value="3"]', plannerForm);
  const update = () => {
   const val = n => Number($(`input[name=${n}]:checked`, plannerForm).value);
   keepBath.disabled = keepBath.parentElement.hidden = val('change') === 0;
   if (keepBath.disabled && keepBath.checked) $('input[name=stay][value="0"]', plannerForm).checked = true;
   const c = val('change'), s = val('stay'), o = val('only');
   $('#checks').replaceChildren(...[change[c], stay[s], only[o]].map(x => { const li = document.createElement('li'); li.textContent = x.check; return li; }));
   $('#matches').replaceChildren(...matched(c, s).map(r => {
    const p = r.photos[0], a = document.createElement('a'), im = document.createElement('img'), t = document.createElement('strong'), m = document.createElement('span');
    im.src = asset(p.mid); im.alt = p.alt; im.loading = 'lazy'; im.width = 480; im.height = 640;
    t.textContent = r.name; m.textContent = r.area + ', ' + r.days;
    a.href = root + p.src; a.dataset.room = r.id; a.dataset.photo = 0; a.append(im, t, m); return a;
   }));
   $('#takeplan').href = url('contact/') + '?plan=' + c + s + o + '#quote';
  };
  plannerForm.onchange = update; plannerForm.onsubmit = e => e.preventDefault(); update();
 }

 // The room finder has just taken its place, so line up any #link again.
 const landing = () => { const h = location.hash.slice(1), el = h && (document.getElementById(h) || Object.hasOwn(old, h) && $(old[h])); if (el) el.scrollIntoView({behavior: 'instant'}); };
 landing();
 document.fonts?.ready.then(() => { if (performance.now() < 2500) landing(); });

 const form = $('#enquiry'), dock = $('.dock');
 // The bottom bar steps aside while the form is on screen.
 if (form && 'IntersectionObserver' in window) new IntersectionObserver(([e]) => dock.classList.toggle('away', e.isIntersecting), {rootMargin: '0px 0px -80px'}).observe(form);
 if (!form) return;
 const query = new URLSearchParams(location.search);
 const field = n => form.elements.namedItem(n), submit = $('button[type=submit]', form), status = $('.status', form);
 const options = ['bathroom-refits', 'walk-in-showers', 'small-bathrooms', 'en-suites', 'wet-rooms', 'bathroom-panels'];
 const retext = text => $$('.ask a[href^="https://wa.me"], .dock a[href^="https://wa.me"]').forEach(a => a.href = wa(text));
 if (options.includes(query.get('service'))) field('service').selectedIndex = options.indexOf(query.get('service')) + 1;
 const picked = room(query.get('room'));
 if (picked) {
  const about = '“' + picked.name + '” in ' + picked.area;
  field('message').value = 'I’m interested in a bathroom like ' + about + '. ';
  retext('Hi Adrian, could we discuss a bathroom like ' + about + '?');
 }
 const plan = query.get('plan');
 if (/^[0-4][0-3][01]$/.test(plan || '') && !plan.startsWith('03')) {
  const [c, s, o] = Array.from(plan, Number), text = planText(c, s, o);
  field('message').value = text; field('service').selectedIndex = change[c].service;
  retext('Hi Adrian, could we arrange a visit? ' + text);
 }
 const say = (text, bad) => { status.textContent = text; status.classList.toggle('error', !!bad); };
 if (!live) { $('#demo').textContent = 'Preview only. Try the form if you like, nothing gets sent.'; $('#demo').hidden = false; } submit.disabled = false;
 const phone = field('phone');
 phone.addEventListener('input', () => phone.setCustomValidity(''));
 form.addEventListener('input', () => say(''));
 form.addEventListener('submit', async e => {
  e.preventDefault();
  if (submit.disabled) return;
  if (!/^[+()\d .-]+$/.test(phone.value) || !/^\d{9,15}$/.test(phone.value.replace(/\D/g, ''))) { phone.setCustomValidity('Please check the phone number. It should have at least 9 digits.'); phone.reportValidity(); return; }
  if (field('name').value.trim().length < 2) { say('Please add your name.', true); field('name').focus(); return; }
  if (!field('area').value.trim()) { say('Please add your town or postcode.', true); field('area').focus(); return; }
  if (!live) { say('That all looks right. This is a preview, so nothing has been sent to Adrian.'); return; }
  submit.disabled = true; submit.textContent = 'Sending…';
  try {
   const key = document.body.dataset.formKey, {website, ...details} = Object.fromEntries(new FormData(form));
   if (key && website) throw new Error('spam');
   const send = key ? {access_key: key, subject: 'Bathroom visit request from Bolton Bathroom Fitters', from_name: 'Bolton Bathroom Fitters', ...details} : {website, ...details};
   const res = await fetch(key ? 'https://api.web3forms.com/submit' : '/api/enquiry', {method: 'POST', headers: {'Content-Type': 'application/json', Accept: 'application/json'}, body: JSON.stringify(send), signal: AbortSignal.timeout(18000)});
   if (!res.ok || (await res.json()).success !== true) throw new Error('delivery');
   track('generate_lead', {service: field('service').value});
   (window.dataLayer = window.dataLayer || []).push({event: 'ajaxComplete'}); // The existing Google Ads form conversion listens for this name.
   form.reset(); submit.textContent = 'Request sent';
   say('Thanks. Adrian will ring you to arrange a visit.');
   form.querySelectorAll('input,select,textarea').forEach(el => el.disabled = true);
  } catch {
   say('We couldn’t confirm that went through. Please call 07707 768 330 or message Adrian on WhatsApp.', true);
   submit.disabled = false; submit.textContent = 'Try again';
  }
 });
})();
