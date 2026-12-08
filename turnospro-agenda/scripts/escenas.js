// TurnosPro: tu agenda en piloto automático. Una función por línea del guion (la última línea es el cierre de Sumiago, en base.js).
const THEME = { bg: '#0d0b26', glow1: '#5b21b6', glow2: '#4338ca', acc: '#6366f1', chipBg: 'rgba(30,27,75,.92)' };
const KEY = new Set('mano turnospro piloto automático clientes enlace agenda choques automáticos whatsapp desde ocupación ingresos consultorios estudios gratis prueba escríbenos'.split(' '));
const IND = '#6366f1', IND2 = '#818cf8', GOLD = '#eab308', GRIS = '#9ca3af', VERDE = '#22c55e';

function bub(x, y, txt, der, a, col) {
  const w = txt.length * 17.5 + 56;
  const x0 = der ? x - w : x;
  return pop(a, x0 + w / 2, y, R(x0, y - 36, w, 72, 22, col || (der ? IND : '#2a2a40')) + T(x0 + w / 2, y + 12, txt, 32, '#fff', { w: 500 }), 20);
}
function sello(a, cx, cy, txt, col = '#ef4444') {
  if (a <= 0) return '';
  const s = 1.8 - 0.8 * eo(a);
  return `<g opacity="${clamp(a * 3)}" transform="translate(${cx},${cy}) rotate(-12) scale(${s})">` +
    R(-260, -62, 520, 124, 18, 'rgba(239,68,68,.12)', `stroke="${col}" stroke-width="8"`) + T(0, 22, txt, 62, col) + '</g>';
}
const ESC = [
  // 0 ¿Todavía agendas tus citas a mano…?
  (t, li) => {
    let s = sube(pr(t, 0, 0.35), T(80, 200, '¿Agendas a mano?', 74, '#fff', { a: 'start' }), 30);
    let ch = '';
    ch += bub(250, 520, 'Hola, ¿tienes cupo mañana?', false, pr(t, 0.4, 0.7));
    ch += bub(850, 640, 'Déjame revisar...', true, pr(t, at(li, 'mano') - 0.2, at(li, 'mano') + 0.1));
    ch += bub(250, 760, '¿Y a las 3 pm?', false, pr(t, at(li, 'whatsapp'), at(li, 'whatsapp') + 0.3));
    ch += bub(250, 880, '¿Hola? 😕', false, pr(t, at(li, 'clientes'), at(li, 'clientes') + 0.3));
    s += pop(pr(t, 0.05, 0.4), 540, 820, phone(540, 820, 640, 1000, ch));
    const n = at(li, 'llegan');
    s += sello(pr(t, n, n + 0.3), 540, 1180, 'CITA PERDIDA');
    return s;
  },
  // 1 Conoce TurnosPro
  (t, li) => {
    const ic = R(400, 400, 280, 280, 64, IND) + R(470, 480, 140, 130, 16, 'none', 'stroke="#fff" stroke-width="12"') +
      `<path d="M470 520 H610 M505 462 V495 M575 462 V495" stroke="#fff" stroke-width="12" stroke-linecap="round"/>` +
      `<path d="M505 565 l25 25 l45 -48" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
    let s = pop(pr(t, 0.05, 0.45), 540, 540, `<g transform="rotate(${-8 + 8 * eo(pr(t, 0.05, 0.6))} 540 540)">${ic}</g>`);
    const k = at(li, 'turnospro');
    s += pop(pr(t, k - 0.1, k + 0.3), 540, 860, T(540, 900, 'Turnos<tspan fill="' + IND2 + '">Pro</tspan>', 140));
    const a = at(li, 'agenda');
    s += sube(pr(t, a - 0.1, a + 0.3), T(540, 1010, 'Tu agenda,', 58, GRIS, { w: 500 }), 25);
    const p = at(li, 'piloto');
    s += sube(pr(t, p - 0.1, p + 0.3), T(540, 1085, 'en piloto automático', 58, GOLD), 25);
    return s;
  },
  // 2 Tus clientes reservan solos…
  (t, li) => {
    let s = chip('Reservas 24/7', pr(t, 0, 0.3));
    const sel = at(li, 'enlace'), conf = at(li, 'sin');
    let ui = T(270, 440, 'Barbería Estilo', 44, '#fff', { a: 'start' }) + T(270, 485, 'Elige tu servicio', 28, GRIS, { a: 'start', w: 500 });
    const sv = t > at(li, 'solos');
    ui += R(260, 520, 560, 84, 18, sv ? 'rgba(99,102,241,.25)' : 'rgba(255,255,255,.06)', `stroke="${sv ? IND : 'rgba(255,255,255,.12)'}" stroke-width="3"`) + T(290, 574, 'Corte clásico', 32, '#fff', { a: 'start', w: 500 }) + T(790, 574, '$8', 32, IND2, { a: 'end' });
    ui += R(260, 620, 560, 84, 18, 'rgba(255,255,255,.06)') + T(290, 674, 'Corte + barba', 32, '#fff', { a: 'start', w: 500 }) + T(790, 674, '$12', 32, IND2, { a: 'end' });
    ui += T(270, 760, 'Elige el horario', 28, GRIS, { a: 'start', w: 500 });
    ['Lun 7', 'Mar 8', 'Mié 9', 'Jue 10'].forEach((d, k) => {
      const on = k === 1 && t > at(li, 'veinticuatro');
      ui += R(260 + k * 142, 785, 128, 62, 14, on ? IND : 'rgba(255,255,255,.07)') + T(324 + k * 142, 826, d, 26, '#fff', { w: 500 });
    });
    const hs = ['9:00', '9:30', '10:00', '10:30', '11:00', '2:00', '3:00', '3:30', '4:00'], off = [1, 2, 5, 7];
    hs.forEach((h, k) => {
      const x = 260 + (k % 3) * 190, y = 875 + Math.floor(k / 3) * 95, on = k === 3 && t > sel, dis = off.includes(k);
      const a = pr(t, 0.3 + k * 0.08, 0.6 + k * 0.08);
      ui += `<g opacity="${a}">` + R(x, y, 170, 76, 16, on ? IND : 'rgba(255,255,255,.06)', `stroke="${on ? IND2 : 'rgba(255,255,255,.18)'}" stroke-width="2"`) + T(x + 85, y + 50, h, 32, dis ? '#4b5563' : '#fff', { w: 500 }) + '</g>';
    });
    const pr2 = t > conf && t < conf + 0.25 ? 0.95 : 1;
    ui += `<g transform="translate(540,1230) scale(${pr2}) translate(-540,-1230)">` + R(260, 1185, 560, 92, 22, VERDE) + T(540, 1244, 'Confirmar reserva', 36) + '</g>';
    s += pop(pr(t, 0.05, 0.4), 540, 860, phone(540, 860, 640, 1080, ui));
    const ok = pr(t, conf + 0.25, conf + 0.6);
    s += pop(ok, 540, 640, R(170, 570, 740, 150, 30, '#fff', 'filter="drop-shadow(0 10px 30px rgba(0,0,0,.5))"') +
      `<circle cx="250" cy="645" r="44" fill="${VERDE}"/><path d="M228 646 l16 16 l30 -32" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/>` +
      T(320, 640, '¡Reserva confirmada!', 44, '#111', { a: 'start' }) + T(320, 690, 'Mar 8 · 10:30 a.m. · Corte clásico', 28, '#6b7280', { a: 'start', w: 500 }));
    return s;
  },
  // 3 Cada profesional tiene su propia agenda
  (t, li) => {
    let s = chip('Agenda por profesional', pr(t, 0, 0.3));
    s += pop(pr(t, 0.05, 0.4), 540, 800, card(80, 300, 920, 1020, 30));
    const pros = [['C', 'Carlos', IND], ['A', 'Ana', '#ec4899'], ['L', 'Luis', '#14b8a6']];
    pros.forEach(([l, n, c], k) => {
      const x = 360 + k * 230;
      s += pop(pr(t, 0.2 + k * 0.15, 0.5 + k * 0.15), x, 390, `<circle cx="${x}" cy="390" r="44" fill="${c}"/>` + T(x, 406, l, 44) + T(x, 480, n, 32, '#e5e7eb', { w: 500 }));
    });
    ['9:00', '10:00', '11:00', '12:00', '1:00'].forEach((h, k) => {
      s += T(130, 570 + k * 160, h, 28, GRIS, { a: 'start', w: 500 }) + `<line x1="225" y1="${560 + k * 160}" x2="960" y2="${560 + k * 160}" stroke="rgba(255,255,255,.08)" stroke-width="2"/>`;
    });
    const citas = [[0, 0, 'María G.'], [1, 0, 'Pedro R.'], [0, 1, 'Sofía L.'], [1, 1, 'Luis M.'], [2, 1, 'Ana P.'], [0, 2, 'José C.'], [2, 2, 'Diego T.'], [1, 4, 'Carla V.']];
    const fin = at(li, 'choques');
    citas.forEach(([c, r, n], k) => {
      const x = 250 + c * 230, y = 545 + r * 160, a = pr(t, 0.6 + k * (fin - 0.8) / citas.length, 0.9 + k * (fin - 0.8) / citas.length);
      s += pop(a, x + 100, y + 65, R(x, y, 200, 130, 18, pros[c][2]) + T(x + 18, y + 50, n, 30, '#fff', { a: 'start' }) + T(x + 18, y + 92, 'Corte', 26, 'rgba(255,255,255,.75)', { a: 'start', w: 500 }), 15);
    });
    s += pop(pr(t, fin, fin + 0.35), 540, 1370, R(320, 1330, 440, 84, 42, VERDE) + T(540, 1385, '✓ Sin choques', 40));
    return s;
  },
  // 4 Recordatorios automáticos
  (t, li) => {
    let s = chip('Recordatorios automáticos', pr(t, 0, 0.3));
    s += sube(pr(t, 0.1, 0.5), T(540, 470, '9:41', 200, '#fff', { w: 500 }) + T(540, 545, 'lunes, 7 de diciembre', 38, GRIS, { w: 500 }), 30);
    const nota = (y, a, ic, tit, l1, l2) => sube(a, R(90, y, 900, 200, 34, 'rgba(255,255,255,.93)') + ic(y) +
      T(250, y + 62, tit, 30, '#111', { a: 'start' }) + T(950, y + 62, 'ahora', 24, '#9ca3af', { a: 'end', w: 500 }) +
      T(250, y + 110, l1, 30, '#374151', { a: 'start', w: 500 }) + T(250, y + 152, l2, 30, '#374151', { a: 'start', w: 500 }), -80);
    const w = at(li, 'whatsapp'), c = at(li, 'correo');
    s += nota(640, pr(t, w - 0.15, w + 0.25), y => R(130, y + 40, 90, 90, 22, VERDE) + `<circle cx="175" cy="${y + 85}" r="24" fill="none" stroke="#fff" stroke-width="6"/>`,
      'WhatsApp · TurnosPro', 'Hola María, te recordamos tu cita', 'mañana a las 10:30 a.m.');
    s += nota(870, pr(t, c - 0.15, c + 0.25), y => R(130, y + 40, 90, 90, 22, IND) + R(150, y + 65, 50, 38, 6, 'none', 'stroke="#fff" stroke-width="5"') + `<path d="M150 ${y + 68} l25 20 l25 -20" stroke="#fff" stroke-width="5" fill="none"/>`,
      'Correo · TurnosPro', 'Recordatorio: Corte clásico', 'Mar 8 · 10:30 a.m. con Carlos');
    const n = at(li, 'nadie');
    s += pop(pr(t, n, n + 0.35), 540, 1200, R(290, 1150, 500, 100, 50, IND) + T(540, 1216, '✓ Nadie falta', 44));
    return s;
  },
  // 5 Panel de control
  (t, li) => {
    let s = chip('Panel de control', pr(t, 0, 0.3));
    const c = at(li, 'citas'), ing = at(li, 'ingresos'), oc = at(li, 'ocupación');
    const stat = (x, a, tit, val, col) => pop(a, x + 140, 410, card(x, 290, 280, 240, 26) + T(x + 140, 350, tit, 28, GRIS, { w: 500 }) + val, 20);
    s += stat(80, pr(t, 0.1, 0.4), 'Citas hoy', T(220, 470, Math.round(18 * eo(pr(t, c, c + 1))), 96));
    s += stat(400, pr(t, ing - 0.3, ing), 'Ingresos', T(540, 470, '$' + Math.round(245 * eo(pr(t, ing, ing + 1))), 90, VERDE));
    const o = 0.87 * eo(pr(t, oc, oc + 1)), C = 2 * Math.PI * 62;
    s += stat(720, pr(t, oc - 0.3, oc), 'Ocupación', `<circle cx="860" cy="440" r="62" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="16"/>` +
      `<circle cx="860" cy="440" r="62" fill="none" stroke="${IND2}" stroke-width="16" stroke-dasharray="${C * o} ${C}" transform="rotate(-90 860 440)" stroke-linecap="round"/>` + T(860, 452, Math.round(o * 100) + '%', 36));
    s += pop(pr(t, 0.3, 0.6), 540, 780, card(80, 570, 920, 430, 26) + T(120, 630, 'Citas de la semana', 32, '#fff', { a: 'start' }));
    [0.5, 0.7, 0.55, 0.8, 0.9, 1, 0.35].forEach((v, k) => {
      const h = 260 * v * eo(pr(t, 0.6 + k * 0.12, 1.1 + k * 0.12)), x = 150 + k * 120;
      s += R(x, 960 - h, 70, h, 10, k === 5 ? IND2 : IND) + T(x + 35, 990, 'LMMJVSD'[k], 24, GRIS, { w: 500 });
    });
    [['10:30', 'María G. · Corte'], ['11:00', 'Pedro R. · Barba']].forEach(([h, n], k) => {
      s += sube(pr(t, 1.2 + k * 0.3, 1.6 + k * 0.3), card(80, 1030 + k * 120, 920, 100, 20) + T(120, 1093 + k * 120, h, 32, IND2, { a: 'start' }) + T(260, 1093 + k * 120, n, 32, '#fff', { a: 'start', w: 500 }) +
        R(790, 1055 + k * 120, 180, 52, 26, VERDE) + T(880, 1091 + k * 120, 'Confirmar', 26), 30);
    });
    return s;
  },
  // 6 Ideal para…
  (t, li) => {
    let s = chip('Ideal para tu negocio', pr(t, 0, 0.3));
    const it = [['💈', 'Barberías', 'barberías'], ['💅', 'Salones de belleza', 'salones'], ['🩺', 'Consultorios', 'consultorios'], ['🔧', 'Talleres', 'talleres'], ['📸', 'Estudios', 'estudios']];
    it.forEach(([e, n, w], k) => {
      const x = k < 4 ? 110 + (k % 2) * 440 : 330, y = 300 + Math.floor(k / 2) * 330, a = at(li, w);
      s += pop(pr(t, a - 0.2, a + 0.15), x + 200, y + 150, card(x, y, 420, 300, 30) + `<text x="${x + 210}" y="${y + 150}" text-anchor="middle" font-size="110">${e}</text>` + T(x + 210, y + 240, n, n.length > 14 ? 34 : 40));
    });
    return s;
  },
  // 7 Empieza gratis…
  (t, li) => {
    let s = sube(pr(t, 0, 0.3), T(540, 300, 'Empieza', 84), 30);
    s += pop(pr(t, 0.1, 0.45), 540, 410, T(540, 460, 'GRATIS', 170, GOLD));
    const b = at(li, 'básico'), pul = t > b ? 1 + 0.04 * Math.sin((t - b) * 7) : 1;
    const plan = (x, n, p, d, on, a) => pop(a, x + 140, 690, `<g transform="translate(${x + 140},690) scale(${on ? pul * 1.06 : 1}) translate(${-x - 140},-690)">` +
      R(x, 530, 280, 320, 28, on ? IND : 'rgba(255,255,255,.06)', `stroke="${on ? IND2 : 'rgba(255,255,255,.15)'}" stroke-width="3"`) +
      T(x + 140, 595, n, 36) + T(x + 140, 710, p, 96) + T(x + 140, 760, '/mes', 26, 'rgba(255,255,255,.7)', { w: 500 }) + T(x + 140, 815, d, 24, 'rgba(255,255,255,.8)', { w: 500 }) + '</g>', 20);
    s += plan(80, 'Gratis', '$0', '30 citas/mes', false, pr(t, 0.4, 0.7));
    s += plan(400, 'Básico', '$9', '300 citas/mes', t > b, pr(t, 0.55, 0.85));
    s += plan(720, 'Pro', '$19', 'ilimitadas', false, pr(t, 0.7, 1.0));
    const c = at(li, 'catorce');
    s += pop(pr(t, c - 0.1, c + 0.25), 540, 950, R(110, 900, 860, 100, 22, 'rgba(234,179,8,.12)', `stroke="${GOLD}" stroke-width="3"`) + T(540, 963, '14 días del plan Básico · sin tarjeta', 38));
    const w = at(li, 'escríbenos');
    s += pop(pr(t, w - 0.1, w + 0.25), 540, 1110, wsp(540, 1110, 640, '0424-612-5408'));
    s += sube(pr(t, w + 0.2, w + 0.5), T(540, 1240, 'turnospro.redcore360.com', 44), 20);
    return s;
  },
];
