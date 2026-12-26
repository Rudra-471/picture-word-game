{
// ---------- data & saved progress ----------
const WORDS = window.WORDS, LEVELS = window.LEVELS;
const byId = Object.fromEntries(WORDS.map(w => [w.id, w]));
const CATS = ['All', 'Animals', 'Birds', 'Vegetables', 'Fruits', 'Flowers'];
const PRAISE = ['Great job!', 'Well done!', 'Super!', 'Fantastic!', 'You did it!', 'Brilliant!'];
const OWN_ART = ['png', 'jpg', 'webp']; // assets/images/LS###.<ext> overrides the built-in picture
const KEY = 'look-listen-spell.v1';

const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

let save = {};
try { save = JSON.parse(localStorage.getItem(KEY)) || {} } catch (e) {}
save.stars ||= {};
save.level ||= 1;
save.cat ||= 'All';
if (save.sound === undefined) save.sound = true;
const persist = () => { try { localStorage.setItem(KEY, JSON.stringify(save)) } catch (e) {} };

const pool = (level, cat) => WORDS.filter(w => w.level === level && (cat === 'All' || w.cat === cat));
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]] } return a };

// ---------- sound & speech ----------
let ctx = null;
function tone(freqs, dur = .12, type = 'triangle', vol = .18) {
  if (!save.sound) return;
  try {
    ctx ||= new (window.AudioContext || window.webkitAudioContext)();
    freqs.forEach((f, i) => {
      const o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime + i * dur * .8;
      o.type = type; o.frequency.value = f;
      g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.001, t + dur * 1.6);
      o.connect(g).connect(ctx.destination); o.start(t); o.stop(t + dur * 1.7);
    });
  } catch (e) {}
}
const sfx = {
  pick: () => tone([520], .06, 'sine', .12),
  drop: () => tone([660], .07, 'sine', .14),
  bad: () => tone([300, 220], .16, 'square', .07),
  win: () => tone([523, 659, 784, 1047], .13),
};

let voice = null;
function pickVoice() {
  const vs = window.speechSynthesis?.getVoices() || [];
  voice = vs.find(v => /en[-_]IN/i.test(v.lang)) || vs.find(v => /en[-_]GB/i.test(v.lang)) || vs.find(v => /^en/i.test(v.lang)) || null;
}
if (window.speechSynthesis) { pickVoice(); speechSynthesis.onvoiceschanged = pickVoice }

function say(text, { queue = false, rate = .8 } = {}) {
  if (!save.sound || !window.speechSynthesis) return;
  if (!queue) speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  if (voice) u.voice = voice;
  u.lang = voice?.lang || 'en-IN';
  u.rate = rate; u.pitch = 1.1;
  speechSynthesis.speak(u);
}

// Your own recording in assets/audio/LS###.mp3 is used when it exists; otherwise the browser's voice.
const noAudio = new Set();
let clip = null;
function pronounce(w, { queue = false } = {}) {
  if (!save.sound) return;
  const btn = $('#say'); btn.classList.remove('talk'); void btn.offsetWidth; btn.classList.add('talk');
  if (noAudio.has(w.id)) return say(w.word, { queue, rate: .75 });
  clip?.pause();
  clip = new Audio(`assets/audio/${w.id}.mp3`);
  let fell = false;
  const fallback = () => { if (fell) return; fell = true; noAudio.add(w.id); say(w.word, { queue, rate: .75 }) };
  clip.onerror = fallback;
  const start = () => clip.play().catch(e => { if (e.name !== 'NotAllowedError') fallback() });
  if (queue && window.speechSynthesis?.speaking) setTimeout(start, 1100); else start();
}

// ---------- pictures ----------
function picture(el, w, { credit } = {}) {
  el.dataset.cat = w.cat;
  el.dataset.id = w.id;
  // illustration first, then photo, then emoji
  const src = w.art || w.photo;
  el.innerHTML = src
    ? `<img src="${esc(src)}" alt="${esc(w.word)}" draggable="false">`
    : `<span class="emoji" role="img" aria-label="${esc(w.word)}">${w.emoji || ''}</span>`;
  if (credit) credit.innerHTML = !w.art && w.photo && w.credit ? `Photo: <a href="${esc(w.src)}" target="_blank" rel="noopener">${esc(w.credit)}</a>` : '';
  // try the school's own artwork for this word id, if any
  const tryOwn = i => {
    if (i >= OWN_ART.length) return;
    const img = new Image();
    img.onload = () => {
      if (el.dataset.id !== w.id) return;
      el.innerHTML = ''; img.alt = w.word; img.draggable = false; el.append(img);
      if (credit) credit.innerHTML = '';
    };
    img.onerror = () => tryOwn(i + 1);
    img.src = `assets/images/${w.id}.${OWN_ART[i]}`;
  };
  tryOwn(0);
}

// ---------- menu ----------
function renderMenu() {
  $('#levels').innerHTML = Object.entries(LEVELS).map(([n, name]) => {
    const ws = pool(+n, 'All');
    const got = ws.filter(w => save.stars[w.id]).length;
    return `<button class="lv" role="radio" data-level="${n}" aria-checked="${+n === save.level}">
      <span class="n">Level ${n}</span>
      <span class="blocks">${'<i></i>'.repeat(+n + 2)}</span>
      <span class="name">${esc(name)}</span>
      <span class="count">${ws.length} words · ${got} spelled</span>
      <span class="prog"><i style="width:${(got / ws.length * 100).toFixed(1)}%"></i></span>
    </button>`;
  }).join('');
  $('#cats').innerHTML = CATS.map(c => {
    const n = pool(save.level, c).length;
    return `<button class="chip" role="radio" data-cat="${c}" aria-checked="${c === save.cat}">${c}<small>${n}</small></button>`;
  }).join('');
  $('#start').textContent = `Let's play · ${pool(save.level, save.cat).length} words`;
}

$('#levels').addEventListener('click', e => {
  const b = e.target.closest('.lv'); if (!b) return;
  save.level = +b.dataset.level; save.cat = 'All'; persist(); renderMenu();
});
$('#cats').addEventListener('click', e => {
  const b = e.target.closest('.chip'); if (!b) return;
  save.cat = b.dataset.cat; persist(); renderMenu();
});

function show(screen) {
  $('#menu').hidden = screen !== 'menu';
  $('#play').hidden = screen !== 'play';
  $('#home').hidden = $('#meter').hidden = screen !== 'play';
  $('#win').hidden = $('#done').hidden = true;
  if (screen === 'menu') renderMenu();
}

// ---------- a round ----------
// S.tiles[id] = letter; S.slots[i] = tile id or null; S.tray[pos] = tile id or null (each tile has a fixed home pos)
let S = null;

function startSession(queue) {
  S = { queue: queue || shuffle(pool(save.level, save.cat).map(w => w.id)), idx: 0, earned: 0 };
  show('play');
  loadWord();
}

function loadWord() {
  const w = byId[S.queue[S.idx]];
  const target = [...w.word.toUpperCase()].filter(c => c !== ' ');
  let order;
  do { order = shuffle(target.map((_, i) => i)) } while (target.length > 1 && order.every((id, i) => target[id] === target[i]));
  Object.assign(S, {
    w, target, tiles: target.slice(), tray: order, home: {},
    slots: target.map(() => null), tries: 0, hints: 0, done: false, busy: false, marks: {},
  });
  order.forEach((id, pos) => S.home[id] = pos);
  $('#meterFill').style.width = `${S.idx / S.queue.length * 100}%`;
  $('#meterText').textContent = `${S.idx + 1} / ${S.queue.length}`;
  picture($('#art'), w, { credit: $('#credit') });
  const pic = $('#pic'); pic.classList.remove('pop'); void pic.offsetWidth; pic.classList.add('pop');
  sizeTiles();
  render();
  setTimeout(() => pronounce(w), 350);
  announce(`New word. ${target.length} letters.`);
}

function sizeTiles() {
  const groups = S.w.word.split(' ').map(g => g.length);
  const longest = Math.max(...groups);
  const avail = Math.min(document.querySelector('main').clientWidth - 32, 900);
  const gap = longest > 8 ? 4 : 6;
  const t = Math.max(26, Math.min(68, Math.floor((avail - gap * (longest - 1)) / longest)));
  document.documentElement.style.setProperty('--t', t + 'px');
  $('#slots').style.setProperty('--gap', gap + 'px');
  document.querySelectorAll('.slots .w').forEach(g => g.style.gap = gap + 'px');
}

const tileHTML = id => `<button class="tile" data-tile="${id}" aria-label="Letter ${S.tiles[id]}">${S.tiles[id]}</button>`;

function render() {
  let i = 0;
  const gap = $('#slots').style.getPropertyValue('--gap') || '6px';
  $('#slots').innerHTML = S.w.word.split(' ').map(g => `<div class="w" style="gap:${gap}">${[...g].map(() => {
    const k = i++, id = S.slots[k], m = S.marks[k] || '';
    return `<div class="slot ${id != null ? 'filled' : ''} ${m}" data-slot="${k}" style="--i:${k}" aria-label="Box ${k + 1}${id != null ? ': ' + S.tiles[id] : ', empty'}">${id != null ? tileHTML(id) : ''}</div>`;
  }).join('')}</div>`).join('');
  $('#tray').innerHTML = S.tray.map(id => `<div class="home">${id != null ? tileHTML(id) : ''}</div>`).join('');
  $('#hint').disabled = S.done;
}

const where = id => { const i = S.slots.indexOf(id); return i >= 0 ? { slot: i } : { tray: S.home[id] } };

function lift(id) {
  const at = where(id);
  if (at.slot != null) S.slots[at.slot] = null; else S.tray[at.tray] = null;
  return at;
}

function placeAt(id, k) {
  const occupant = S.slots[k];
  if (occupant === id) return;
  const from = lift(id);
  if (occupant != null) { // swap: the letter already there goes where this one came from
    if (from.slot != null) S.slots[from.slot] = occupant; else S.tray[S.home[occupant]] = occupant;
  }
  S.slots[k] = id;
  delete S.marks[k];
  sfx.drop();
  render();
  bump(id);
  check();
}

function toTray(id) {
  const from = lift(id);
  if (from.slot != null) delete S.marks[from.slot];
  S.tray[S.home[id]] = id;
  sfx.pick();
  render();
  bump(id);
}

const bump = id => document.querySelector(`.tile[data-tile="${id}"]`)?.classList.add('land');

function tap(id) {
  if (S.slots.includes(id)) return toTray(id);
  const k = S.slots.indexOf(null);
  if (k >= 0) placeAt(id, k);
}

function check() {
  if (S.slots.includes(null)) return;
  const wrong = S.slots.map((id, k) => S.tiles[id] !== S.target[k] ? k : -1).filter(k => k >= 0);
  if (!wrong.length) return win();
  S.tries++; S.busy = true;
  S.slots.forEach((_, k) => S.marks[k] = wrong.includes(k) ? 'bad' : 'good');
  render();
  sfx.bad();
  say('Oops! Try again.');
  announce(`Not quite. ${wrong.length} letter${wrong.length > 1 ? 's' : ''} in the wrong place. Try again.`);
  setTimeout(() => {
    wrong.forEach(k => { const id = S.slots[k]; S.slots[k] = null; S.tray[S.home[id]] = id; delete S.marks[k] });
    S.busy = false;
    render();
  }, 1300);
}

function hint() {
  if (S.done || S.busy) return;
  const k = S.slots.findIndex((id, k) => id == null || S.tiles[id] !== S.target[k]);
  if (k < 0) return;
  const want = S.target[k];
  // a free tile with the right letter: from the tray first, else one sitting in a wrong box
  const free = S.tray.find(id => id != null && S.tiles[id] === want) ??
    S.slots.find((id, j) => id != null && j !== k && S.tiles[id] === want && S.tiles[id] !== S.target[j]);
  if (free == null) return;
  if (S.slots[k] != null) { const o = S.slots[k]; S.slots[k] = null; S.tray[S.home[o]] = o }
  S.hints++;
  placeAt(free, k);
  if (!S.done) { S.marks[k] = 'hinted'; render(); say(want.toLowerCase()) }
}

function win() {
  S.done = true;
  const stars = S.tries + S.hints === 0 ? 3 : S.tries + S.hints <= 2 ? 2 : 1;
  save.stars[S.w.id] = Math.max(save.stars[S.w.id] || 0, stars); persist();
  S.earned += stars;
  S.marks = {};
  render();
  $('#slots').classList.add('won');
  sfx.win();
  confetti();
  const praise = PRAISE[Math.random() * PRAISE.length | 0];
  say(praise);
  pronounce(S.w, { queue: true });
  announce(`${praise} ${S.w.word}.`);
  setTimeout(() => {
    $('#slots').classList.remove('won');
    $('#winTitle').textContent = praise;
    $('#winStars').innerHTML = [0, 1, 2].map(i => `<svg viewBox="0 0 24 24" class="${i < stars ? 'on' : ''}" style="--i:${i}"><path d="M12 2.5l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17l-5.9 3.3 1.3-6.5-4.9-4.5 6.6-.8z"/></svg>`).join('');
    picture($('#winArt'), S.w);
    $('#winWord').textContent = S.w.word;
    $('#next').textContent = S.idx + 1 < S.queue.length ? 'Next word' : 'Finish';
    $('#win').hidden = false;
    $('#next').focus();
  }, reduced ? 300 : 1500);
}

function next() {
  $('#win').hidden = true;
  if (++S.idx < S.queue.length) return loadWord();
  $('#meterFill').style.width = '100%';
  const n = S.queue.length;
  $('#doneText').textContent = `You spelled ${n} word${n > 1 ? 's' : ''} and earned ${S.earned} of ${n * 3} stars.`;
  $('#done').hidden = false;
  sfx.win(); confetti(); say('All done! Amazing work!');
}

const announce = t => { $('#live').textContent = t };

// ---------- drag & drop (mouse, pen and touch) ----------
let drag = null;

$('#play').addEventListener('pointerdown', e => {
  const t = e.target.closest('.tile');
  if (!t || S.done || S.busy || e.button > 0) return;
  e.preventDefault();
  drag = { id: +t.dataset.tile, x0: e.clientX, y0: e.clientY, moved: false, ghost: null, over: null };
});

addEventListener('pointermove', e => {
  if (!drag) return;
  if (!drag.moved && Math.hypot(e.clientX - drag.x0, e.clientY - drag.y0) > 6) {
    drag.moved = true;
    const src = document.querySelector(`.tile[data-tile="${drag.id}"]`);
    src.classList.add('lifted');
    drag.ghost = src.cloneNode(true);
    drag.ghost.classList.remove('lifted', 'land');
    drag.ghost.classList.add('ghost-tile');
    document.body.append(drag.ghost);
    sfx.pick();
  }
  if (!drag.moved) return;
  drag.ghost.style.left = e.clientX + 'px';
  drag.ghost.style.top = e.clientY + 'px';
  const k = slotNear(e.clientX, e.clientY);
  if (k !== drag.over) {
    document.querySelector('.slot.over')?.classList.remove('over');
    if (k != null) document.querySelector(`.slot[data-slot="${k}"]`).classList.add('over');
    drag.over = k;
  }
});

function endDrag(e, cancelled) {
  if (!drag) return;
  const d = drag; drag = null;
  d.ghost?.remove();
  document.querySelector('.slot.over')?.classList.remove('over');
  document.querySelector('.tile.lifted')?.classList.remove('lifted');
  if (cancelled) return;
  if (!d.moved) return tap(d.id);
  const k = slotNear(e.clientX, e.clientY);
  if (k != null) placeAt(d.id, k);
  else if (S.slots.includes(d.id)) toTray(d.id); // dragged out of a box: back to the tray
}
addEventListener('pointerup', e => endDrag(e, false));
addEventListener('pointercancel', e => endDrag(e, true));

// the box under the finger, or the nearest one within reach (small hands are not precise)
function slotNear(x, y) {
  let best = null, bestD = Infinity;
  document.querySelectorAll('.slot').forEach(s => {
    const r = s.getBoundingClientRect();
    const dx = Math.max(r.left - x, 0, x - r.right), dy = Math.max(r.top - y, 0, y - r.bottom);
    const dist = Math.hypot(dx, dy);
    if (dist < bestD) { bestD = dist; best = +s.dataset.slot }
  });
  return bestD <= 36 ? best : null;
}

// ---------- keyboard: type letters, Backspace to undo, Enter for next ----------
addEventListener('keydown', e => {
  if (!S || $('#play').hidden || e.ctrlKey || e.metaKey || e.altKey) return;
  if (!$('#win').hidden) { if (e.key === 'Enter' && document.activeElement?.tagName !== 'BUTTON') next(); return }
  if (S.done || S.busy) return;
  if (/^[a-z]$/i.test(e.key)) {
    const id = S.tray.find(id => id != null && S.tiles[id] === e.key.toUpperCase());
    if (id != null) { e.preventDefault(); tap(id) }
  } else if (e.key === 'Backspace') {
    const k = S.slots.findLastIndex(id => id != null);
    if (k >= 0) { e.preventDefault(); toTray(S.slots[k]) }
  }
});

// ---------- confetti ----------
function confetti() {
  if (reduced) return;
  const cv = $('#fx'), c = cv.getContext('2d'), dpr = devicePixelRatio || 1;
  cv.width = innerWidth * dpr; cv.height = innerHeight * dpr; c.scale(dpr, dpr);
  const colors = ['#ff7a45', '#ffc21a', '#2fb35a', '#5bb8ff', '#ff5d8f', '#9b6bff'];
  const ps = Array.from({ length: 160 }, () => ({
    x: innerWidth / 2 + (Math.random() - .5) * 160, y: innerHeight * .42,
    vx: (Math.random() - .5) * 15, vy: -Math.random() * 15 - 5,
    r: Math.random() * Math.PI, vr: (Math.random() - .5) * .3,
    w: 7 + Math.random() * 7, h: 10 + Math.random() * 8, col: colors[Math.random() * colors.length | 0],
  }));
  const t0 = performance.now();
  const step = now => {
    c.clearRect(0, 0, innerWidth, innerHeight);
    const age = (now - t0) / 1000;
    ps.forEach(p => {
      p.vy += .42; p.vx *= .99; p.x += p.vx; p.y += p.vy; p.r += p.vr;
      c.save(); c.translate(p.x, p.y); c.rotate(p.r); c.globalAlpha = Math.max(0, 1 - age / 2.6);
      c.fillStyle = p.col; c.fillRect(-p.w / 2, -p.h / 2, p.w, p.h * Math.abs(Math.cos(p.r * 2))); c.restore();
    });
    if (age < 2.6) requestAnimationFrame(step); else c.clearRect(0, 0, innerWidth, innerHeight);
  };
  requestAnimationFrame(step);
}

// ---------- buttons ----------
$('#start').addEventListener('click', () => startSession());
$('#say').addEventListener('click', () => pronounce(S.w));
$('#winSay').addEventListener('click', () => pronounce(S.w));
$('#hint').addEventListener('click', hint);
$('#reset').addEventListener('click', () => {
  if (S.done || S.busy) return;
  S.slots.forEach(id => { if (id != null) S.tray[S.home[id]] = id });
  S.slots = S.slots.map(() => null); S.marks = {};
  sfx.pick(); render();
});
$('#skip').addEventListener('click', () => { if (!S.busy) { S.done = true; next() } });
$('#next').addEventListener('click', next);
$('#again').addEventListener('click', () => startSession(shuffle(S.queue)));
$('#levelsBtn').addEventListener('click', () => show('menu'));
$('#home').addEventListener('click', () => { window.speechSynthesis?.cancel(); show('menu') });
const soundBtn = $('#sound');
const syncSound = () => { soundBtn.setAttribute('aria-pressed', save.sound); soundBtn.setAttribute('aria-label', save.sound ? 'Sound on' : 'Sound off') };
soundBtn.addEventListener('click', () => { save.sound = !save.sound; persist(); syncSound(); if (!save.sound) window.speechSynthesis?.cancel() });
addEventListener('resize', () => { if (S?.w && !$('#play').hidden) { sizeTiles(); render() } });

// ---------- start ----------
syncSound();
show('menu');
}
