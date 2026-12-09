// Motor común de los videos de socios (9:16). Las escenas viven en escenas.js.
const W = 1080, H = 1920;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pr = (t, a, b) => clamp((t - a) / (b - a));
const eo = x => 1 - Math.pow(1 - clamp(x), 3);
const eio = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const back = (x, s = 1.7) => { x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1; };
const norm = w => w.toLowerCase().replace(/[^a-záéíóúñü0-9]/g, '');
// momento en que la voz dice la palabra (n = ocurrencia dentro de la línea li)
function at(li, word, n = 1) {
  let c = 0;
  for (const w of WORDS) if (w.p === li && norm(w.w).startsWith(word)) { c++; if (c === n) return w.t0 - TIM.segs[li].start; }
  return 0.4;
}
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
// texto
function T(x, y, s, fs, col = '#fff', o = {}) {
  return `<text x="${x}" y="${y}" text-anchor="${o.a || 'middle'}" font-family="Poppins" font-weight="${o.w || 700}" font-size="${fs}" fill="${col}" ${o.x || ''}>${s}</text>`;
}
function R(x, y, w, h, r, fill, o = '') { return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" ${o}/>`; }
// aparece con rebote: escala desde el centro (cx,cy) y sube un poco
function pop(a, cx, cy, inner, dy = 40) {
  if (a <= 0) return '';
  const s = 0.6 + 0.4 * back(a), y = (1 - eo(a)) * dy;
  return `<g opacity="${clamp(a * 2)}" transform="translate(${cx},${cy + y}) scale(${s}) translate(${-cx},${-cy})">${inner}</g>`;
}
// aparece deslizando desde abajo
function sube(a, inner, dy = 60) {
  if (a <= 0) return '';
  return `<g opacity="${eo(a)}" transform="translate(0,${(1 - eo(a)) * dy})">${inner}</g>`;
}
// tarjeta oscura tipo vidrio
function card(x, y, w, h, r = 28, o = '') {
  return R(x, y, w, h, r, THEME.bgs ? 'rgba(0,0,0,.22)' : 'rgba(255,255,255,.06)', `stroke="rgba(255,255,255,${THEME.bgs ? '.35' : '.14'})" stroke-width="2" ${o}`);
}
// etiqueta superior "• texto"
function chip(txt, a, y = 190) {
  if (a <= 0) return '';
  const w = txt.length * 21 + 90;
  const inner = R(540 - w / 2, y - 38, w, 76, 38, THEME.chipBg, `stroke="${THEME.acc}" stroke-width="3"`) +
    `<circle cx="${540 - w / 2 + 36}" cy="${y}" r="7" fill="${THEME.acc}"/>` + T(540 + 14, y + 13, txt, 36);
  return pop(a, 540, y, inner, 20);
}
// celular
function phone(cx, cy, w, h, inner, o = {}) {
  const x = cx - w / 2, y = cy - h / 2, id = 'ph' + Math.round(cx) + Math.round(cy);
  return `<defs><clipPath id="${id}"><rect x="${x + 14}" y="${y + 14}" width="${w - 28}" height="${h - 28}" rx="46"/></clipPath></defs>` +
    R(x, y, w, h, 60, o.frame || '#0b0b14', `stroke="${o.stroke || 'rgba(255,255,255,.35)'}" stroke-width="4"`) +
    R(x + 14, y + 14, w - 28, h - 28, 46, o.screen || '#141428') +
    `<g clip-path="url(#${id})">${inner}</g>` + R(cx - 70, y + 26, 140, 26, 13, '#000');
}
// fondo oscuro con manchas de luz que se mueven despacio
function fondo(t, i = 0) {
  if (THEME.bgs) {
    const [c1, c2] = THEME.bgs[i % THEME.bgs.length];
    let r = `<defs><linearGradient id="fg${i}" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></linearGradient></defs>` + R(0, 0, W, H, 0, `url(#fg${i})`);
    for (let k = 0; k < 16; k++) { const a0 = k / 16 * Math.PI * 2 + t * 0.06, a1 = a0 + Math.PI / 16; r += `<path d="M540 760 L${540 + Math.cos(a0) * 1700} ${760 + Math.sin(a0) * 1700} L${540 + Math.cos(a1) * 1700} ${760 + Math.sin(a1) * 1700}Z" fill="#fff" opacity=".06"/>`; }
    for (let k = 0; k < 7; k++) { const x = (k * 173 + t * 22 * (k % 2 ? 1 : -1)) % 1180 - 50, y = (k * 311) % 1900; r += `<circle cx="${x}" cy="${y}" r="${30 + (k * 17) % 50}" fill="#fff" opacity=".07"/>`; }
    return r;
  }
  const a = 540 + 160 * Math.sin(t * 0.35), b = 1350 + 120 * Math.cos(t * 0.3);
  return R(0, 0, W, H, 0, THEME.bg) +
    `<circle cx="${a}" cy="${b}" r="620" fill="${THEME.glow1}" opacity=".55" filter="url(#bl)"/>` +
    `<circle cx="${1000 - a * 0.6}" cy="${380 + 80 * Math.sin(t * 0.4)}" r="420" fill="${THEME.glow2}" opacity=".35" filter="url(#bl)"/>`;
}
// botón de WhatsApp
function wsp(cx, cy, w, txt, fs = 52) {
  return R(cx - w / 2, cy - 55, w, 110, 55, '#22c55e') +
    `<g transform="translate(${cx - w / 2 + 70},${cy})"><circle r="26" fill="none" stroke="#fff" stroke-width="6"/><path d="M-18 16 L-24 30 L-8 24" fill="#fff"/></g>` +
    T(cx + 30, cy + fs * 0.36, txt, fs);
}
// ---------- cierre de Sumiago (fondo blanco con corazones) ----------
const HEARTS = Array.from({ length: 26 }, (_, i) => ({ x: (i * 397) % 1080, y: (i * 733) % 1920, s: 18 + (i * 7) % 30, v: 30 + (i * 13) % 50, o: .25 + (i % 5) * .08 }));
function heart(x, y, s, o) {
  return `<path transform="translate(${x},${y}) scale(${s / 20})" d="M0 6 C-10 -6 -22 4 0 20 C22 4 10 -6 0 6Z" fill="#f43f5e" opacity="${o}"/>`;
}
function cierre(t, li) {
  let s = R(0, 0, W, H, 0, '#fff8f8');
  for (const h of HEARTS) s += heart(h.x, ((h.y - t * h.v) % 1920 + 1920) % 1920, h.s, h.o * 0.7);
  const a = pr(t, 0, 0.4);
  s += pop(a, 540, 330, T(540, 320, '¿Quieres hacer videos así', 66, '#111'), 20);
  const sw = at(li, 'crearlos') - 0.1, b = pr(t, 0.15, 0.55);
  if (t < sw) s += pop(b, 540, 420, T(540, 420, 'para tu <tspan fill="#e10600">NEGOCIO?</tspan>', 66, '#111'), 20);
  else s += pop(pr(t, sw, sw + 0.35), 540, 420, T(540, 420, 'para <tspan fill="#e10600">VENDERLOS?</tspan>', 66, '#111'), 20);
  const v = at(li, 'visita') - 0.1;
  s += sube(pr(t, v, v + 0.4), T(540, 600, 'Visita el enlace de mi perfil', 44, '#555', { w: 500 }), 30);
  s += pop(pr(t, v + 0.2, v + 0.7), 540, 780, `<image href="data:image/png;base64,${LOGO}" x="230" y="680" width="620" height="206"/>`);
  const d = at(li, 'sumiagocom') - 0.1, pul = 1 + 0.03 * Math.sin(t * 6);
  if (t > d) s += pop(pr(t, d, d + 0.4), 540, 1000, `<g transform="translate(540,1000) scale(${pul}) translate(-540,-1000)">${R(300, 935, 480, 130, 65, '#e10600')}${T(540, 1022, 'sumiago.com', 62)}</g>`);
  return s;
}
// ---------- subtítulos ----------
const CH = []; { let cur = [];
  WORDS.forEach((w, i) => { cur.push(w); const fin = /[,.;:?!]$/.test(w.w) || cur.length >= 4 || (i + 1 < WORDS.length && WORDS[i + 1].p !== w.p); if (fin) { CH.push(cur); cur = []; } });
  if (cur.length) CH.push(cur); }
function subs(t) {
  let c = null; for (const ch of CH) if (ch[0].t0 - 0.05 <= t) c = ch;
  if (!c || t > c[c.length - 1].t1 + 0.5) return '';
  const cierreOn = !THEME.final && c[0].p === TIM.segs.length - 1;
  return `<div class="box${cierreOn ? ' gris' : ''}">` + c.map(w => {
    const k = KEY.has(norm(w.w)); return `<span class="${t >= w.t0 - 0.03 ? 'on' : ''}${k ? ' k' : ''}">${esc(w.w)}</span>`;
  }).join(' ') + '</div>';
}
function render(t) {
  const n = TIM.segs.length; let i = 0;
  for (let k = 0; k < n; k++) if (t >= TIM.segs[k].start - (k ? 0.12 : 0)) i = k;
  const lt = t - TIM.segs[i].start;
  const body = (i === n - 1 && !THEME.final) ? cierre(lt, i) : fondo(t, i) + ESC[i](lt, i);
  let fl = ''; const d = t - TIM.segs[i].start;
  if (i > 0 && d > -0.12 && d < 0.16) fl = R(0, 0, W, H, 0, '#fff', `opacity="${(1 - Math.abs(d) / 0.16) * 0.55}"`);
  document.getElementById('sv').innerHTML = `<defs><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="90"/></filter></defs>` + body + fl;
  document.getElementById('cap').innerHTML = subs(t);
}
