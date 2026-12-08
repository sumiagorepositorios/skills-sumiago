// RedCore360: el centro de control de tu ISP. Una función por línea del guion (la última línea es el cierre de Sumiago, en base.js).
const THEME = { bg: '#110607', glow1: '#7f1d1d', glow2: '#991b1b', acc: '#ef4444', chipBg: 'rgba(55,10,14,.92)' };
const KEY = new Set('proveedor manual redcore360 necesita sola plataforma día whatsapp mikrotik olt nap libres desde portal cinco aislada planes gratis escríbenos'.split(' '));
const ROJO = '#ef4444', ROJO2 = '#f87171', GOLD = '#facc15', GRIS = '#9ca3af', VERDE = '#22c55e';

function logo360(cx, cy, r, girar) {
  return `<g transform="translate(${cx},${cy})"><circle r="${r}" fill="none" stroke="${ROJO}" stroke-width="${r * 0.2}"/>` +
    `<circle r="${r}" fill="none" stroke="#fff" stroke-width="${r * 0.2}" stroke-dasharray="${r * 0.6} ${r * 5.7}" transform="rotate(${girar})"/>` +
    `<circle r="${r * 0.78}" fill="#1a0a0c"/>${T(0, r * 0.25, '360', r * 0.72)}</g>`;
}
function marca(cx, y, fs) { return T(cx, y, 'RedCore<tspan fill="' + ROJO + '">360</tspan>', fs); }
const ESC = [
  // 0 ¿Todavía manejas tu proveedor de internet con hojas de cálculo…?
  (t, li) => {
    let s = sube(pr(t, 0, 0.35), T(80, 200, '¿Tu ISP vive en Excel?', 70, '#fff', { a: 'start' }), 30);
    s += pop(pr(t, 0.1, 0.45), 540, 800, R(80, 300, 920, 1000, 18, '#0c1a12', 'stroke="#16a34a" stroke-width="4"'));
    const cols = ['Cliente', 'Plan', 'Pago', 'Estado'], cx = [100, 330, 520, 720];
    cols.forEach((c, k) => { s += `<g opacity="${pr(t, 0.3, 0.6)}">` + R(cx[k], 320, k === 3 ? 260 : (cx[k + 1] - cx[k] - 10), 70, 6, '#15803d') + T(cx[k] + 24, 368, c, 32, '#fff', { a: 'start' }) + '</g>'; });
    const fil = [['Ana R.', '10M', '$??', 'Moroso'], ['Luis P.', '20M', '¿?', '¿Pagó?'], ['Carla M.', '50M', '¿?', 'Pendiente'], ['José T.', '100M', '$??', '#REF!'],
      ['Pedro V.', '10M', '¿?', '¿Cortar?'], ['Rosa L.', '20M', '¿?', 'Moroso'], ['Miguel A.', '50M', '$??', '¿Pagó?'], ['Elena S.', '100M', '¿?', '#¡VALOR!'], ['Juan C.', '10M', '¿?', 'Pendiente']];
    const m = at(li, 'manual');
    fil.forEach((f, r) => {
      const a = pr(t, 0.5 + r * 0.25, 0.75 + r * 0.25), y = 400 + r * 98;
      let row = `<line x1="90" y1="${y + 92}" x2="990" y2="${y + 92}" stroke="rgba(34,197,94,.25)" stroke-width="2"/>`;
      f.forEach((c, k) => { row += T(cx[k] + 24, y + 58, c, 30, k === 3 ? (t > m ? '#f87171' : '#fb923c') : '#d1d5db', { a: 'start', w: 500 }); });
      const sh = t > m ? Math.sin((t + r) * 30) * 3 : 0;
      s += `<g opacity="${a}" transform="translate(${sh},0)">${row}</g>`;
    });
    return s;
  },
  // 1 Conoce RedCore360
  (t, li) => {
    let s = pop(pr(t, 0.05, 0.45), 540, 560, logo360(540, 560, 150, t * 160));
    const k = at(li, 'redcore360');
    s += pop(pr(t, k - 0.1, k + 0.3), 540, 860, marca(540, 900, 130));
    const c = at(li, 'centro'), n = at(li, 'isp');
    s += sube(pr(t, c - 0.1, c + 0.3), T(540, 1010, 'El Centro de Control', 58, '#e5e7eb', { w: 500 }), 25);
    s += sube(pr(t, n - 0.2, n + 0.2), T(540, 1085, 'que tu ISP necesita', 58, GOLD), 25);
    return s;
  },
  // 2 Clientes, red y facturación, en una sola plataforma
  (t, li) => {
    let s = chip('Todo en un solo lugar', pr(t, 0, 0.3));
    [['👥', 'Clientes', 'clientes'], ['📡', 'Red', 'red'], ['🧾', 'Facturación', 'facturación']].forEach(([e, n, w], k) => {
      const x = 90 + k * 310, a = at(li, w);
      s += pop(pr(t, a - 0.2, a + 0.15), x + 140, 450, card(x, 300, 280, 300, 28) + `<text x="${x + 140}" y="${460}" text-anchor="middle" font-size="110">${e}</text>` + T(x + 140, 555, n, 38));
    });
    const p = at(li, 'sola');
    s += pop(pr(t, p - 0.15, p + 0.25), 540, 760, R(120, 690, 840, 140, 28, ROJO) + `<circle cx="210" cy="760" r="40" fill="#fff"/><path d="M192 760 l14 14 l26 -28" stroke="${ROJO}" stroke-width="9" fill="none" stroke-linecap="round"/>` + T(580, 780, 'Una sola plataforma', 54));
    const fl = eo(pr(t, p, p + 0.8));
    for (let k = 0; k < 3; k++) { const x = 230 + k * 310; s += `<line x1="${x}" y1="600" x2="${x + (540 - x) * fl}" y2="${600 + 90 * fl}" stroke="${ROJO2}" stroke-width="5" stroke-dasharray="10 10" opacity="${fl}"/>`; }
    return s;
  },
  // 3 Cobra por Pago Móvil…
  (t, li) => {
    let s = chip('Cobro por Pago Móvil', pr(t, 0, 0.3));
    const b = at(li, 'bcv'), c = at(li, 'conciliación'), w = at(li, 'whatsapp');
    let cd = card(90, 290, 900, 440, 30) + T(140, 370, 'Pago Móvil recibido', 44, '#fff', { a: 'start' }) + T(140, 425, 'Cliente: Ana R. · Plan 20M', 32, GRIS, { a: 'start', w: 500 });
    const bs = 1150 * eo(pr(t, 0.4, 1.4));
    cd += T(140, 545, 'Bs. ' + Math.floor(bs).toLocaleString('es-VE') + ',00', 96, '#fff', { a: 'start' });
    cd += `<g opacity="${pr(t, b - 0.1, b + 0.3)}">` + T(140, 610, '≈ $25,00 · tasa BCV del día', 34, GOLD, { a: 'start', w: 500 }) + '</g>';
    cd += T(140, 690, 'Ref. 004512', 30, GRIS, { a: 'start', w: 500 });
    s += pop(pr(t, 0.1, 0.45), 540, 510, cd);
    s += pop(pr(t, c - 0.15, c + 0.25), 540, 820, R(130, 770, 820, 100, 50, VERDE) + `<circle cx="190" cy="820" r="30" fill="#fff"/><path d="M176 820 l10 11 l20 -22" stroke="${VERDE}" stroke-width="7" fill="none" stroke-linecap="round"/>` + T(570, 836, 'Conciliado automáticamente', 40));
    s += sube(pr(t, w - 0.2, w + 0.2), R(90, 940, 900, 210, 32, 'rgba(255,255,255,.94)') + R(130, 985, 90, 90, 22, VERDE) + `<circle cx="175" cy="1030" r="24" fill="none" stroke="#fff" stroke-width="6"/>` +
      T(250, 1005, 'WhatsApp · RedCore360', 30, '#111', { a: 'start' }) + T(950, 1005, 'ahora', 24, '#9ca3af', { a: 'end', w: 500 }) +
      T(250, 1055, 'Hola Luis, tu factura venció.', 30, '#374151', { a: 'start', w: 500 }) + T(250, 1100, 'Evita el corte: paga hoy.', 30, '#374151', { a: 'start', w: 500 }), -60);
    return s;
  },
  // 4 Corta y reconecta por impago
  (t, li) => {
    let s = chip('MikroTik y OLT', pr(t, 0, 0.3));
    const corta = at(li, 'corta'), rec = at(li, 'reconecta'), mk = at(li, 'mikrotik');
    const cl = [['Ana R.', '192.168.10.21'], ['Luis P.', '192.168.10.34'], ['Carla M.', '192.168.10.40'], ['José T.', '192.168.10.57']];
    cl.forEach(([n, ip], k) => {
      const y = 300 + k * 190;
      let st = ['Activo', VERDE];
      if (k === 1 && t > corta + 0.3) st = ['Cortado', ROJO];
      if (k === 3) st = t > rec + 0.3 ? ['Reconectado', VERDE] : ['Cortado', ROJO];
      const pw = st[0].length * 21 + 60;
      s += sube(pr(t, 0.1 + k * 0.15, 0.4 + k * 0.15), card(80, y, 920, 160, 24) + T(120, y + 68, n, 40, '#fff', { a: 'start' }) + T(120, y + 120, ip, 30, GRIS, { a: 'start', w: 500 }) +
        R(950 - pw, y + 50, pw, 64, 32, st[1]) + T(950 - pw / 2, y + 93, st[0], 32), 30);
    });
    s += pop(pr(t, mk - 0.1, mk + 0.3), 540, 1110, R(150, 1060, 780, 100, 50, 'rgba(239,68,68,.12)', `stroke="${ROJO}" stroke-width="4"`) + T(540, 1124, 'Corte y reconexión por impago', 40));
    return s;
  },
  // 5 Mapa de fibra
  (t, li) => {
    let s = chip('Mapa de fibra', pr(t, 0, 0.3));
    s += pop(pr(t, 0.05, 0.35), 540, 760, R(90, 290, 900, 940, 30, '#160c0e', 'stroke="rgba(255,255,255,.14)" stroke-width="3"'));
    const nd = [[200, 380], [400, 540], [800, 420], [580, 720], [300, 800], [680, 960], [420, 1120], [880, 1140]];
    const ed = [[0, 1], [1, 3], [3, 2], [1, 4], [3, 5], [5, 6], [4, 6], [5, 7]];
    const fin = at(li, 'cajas');
    ed.forEach(([a, b], k) => {
      const p = eo(pr(t, 0.3 + k * (fin - 0.3) / ed.length, 0.3 + (k + 1) * (fin - 0.3) / ed.length));
      const [x1, y1] = nd[a], [x2, y2] = nd[b];
      if (p > 0) s += `<line x1="${x1}" y1="${y1}" x2="${x1 + (x2 - x1) * p}" y2="${y1 + (y2 - y1) * p}" stroke="${ROJO}" stroke-width="7" stroke-linecap="round"/>`;
    });
    nd.forEach(([x, y], k) => { s += pop(pr(t, 0.2 + k * 0.2, 0.45 + k * 0.2), x, y, `<circle cx="${x}" cy="${y}" r="26" fill="${k % 3 === 2 ? '#f97316' : VERDE}" stroke="#fff" stroke-width="4"/>`, 0); });
    const n = at(li, 'nap'), l = at(li, 'libres');
    s += pop(pr(t, n - 0.1, n + 0.3), 760, 760, R(560, 680, 400, 150, 22, '#0f2417', `stroke="${VERDE}" stroke-width="4"`) + T(595, 740, 'NAP-07', 40, '#fff', { a: 'start' }) +
      `<g opacity="${pr(t, l - 0.2, l + 0.2)}">` + T(595, 795, '5 libres · 7 ocupados', 28, '#bbf7d0', { a: 'start', w: 500 }) + '</g>');
    return s;
  },
  // 6 Portal del cliente
  (t, li) => {
    let s = chip('Portal del cliente', pr(t, 0, 0.3));
    let ui = T(250, 460, 'Hola, Ana', 52, '#fff', { a: 'start' }) + T(250, 510, 'Plan Fibra 50 Mbps', 30, GRIS, { a: 'start', w: 500 });
    [['💳', 'Pagar factura'], ['📶', 'Estado del servicio'], ['🛠️', 'Reportar falla'], ['📄', 'Mis facturas']].forEach(([e, n], k) => {
      const y = 570 + k * 140, a = pr(t, at(li, 'autogestionan') - 0.3 + k * 0.25, at(li, 'autogestionan') + k * 0.25);
      ui += sube(a, R(240, y, 600, 110, 20, 'rgba(255,255,255,.07)') + `<text x="300" y="${y + 72}" text-anchor="middle" font-size="50">${e}</text>` + T(350, y + 68, n, 36, '#fff', { a: 'start', w: 500 }), 25);
    });
    s += pop(pr(t, 0.05, 0.4), 540, 790, phone(540, 790, 680, 980, ui, { screen: '#15101f', stroke: 'rgba(99,102,241,.6)' }));
    const sa = at(li, 'sin');
    s += pop(pr(t, sa - 0.1, sa + 0.3), 540, 1340, R(300, 1300, 480, 84, 42, ROJO) + T(540, 1355, 'Sin instalar apps', 38));
    return s;
  },
  // 7 Más de 35 módulos
  (t, li) => {
    let s = chip('Todo incluido', pr(t, 0, 0.3));
    const ic = ['👥', '📡', '🧾', '💳', '🗺️', '📊', '🔔', '🛠️', '📶', '🔒', '📈', '⚙️'];
    ic.forEach((e, k) => {
      const x = 130 + (k % 4) * 210, y = 300 + Math.floor(k / 4) * 210;
      s += pop(pr(t, 0.1 + k * 0.1, 0.35 + k * 0.1), x + 90, y + 90, card(x, y, 180, 180, 26) + `<text x="${x + 90}" y="${y + 120}" text-anchor="middle" font-size="84">${e}</text>`, 15);
    });
    const c = at(li, 'treinta');
    s += pop(pr(t, c - 0.1, c + 0.3), 540, 1000, T(540, 1040, '+' + Math.round(35 * eo(pr(t, c, c + 1))) + ' módulos', 110));
    const b = at(li, 'aislada');
    s += pop(pr(t, b - 0.2, b + 0.2), 540, 1230, R(160, 1170, 760, 120, 30, 'rgba(239,68,68,.12)', `stroke="${ROJO}" stroke-width="4"`) + T(540, 1250, '🔒 Base de datos aislada por ISP', 40));
    return s;
  },
  // 8 Planes desde $20/mes…
  (t, li) => {
    let s = sube(pr(t, 0, 0.3), T(540, 320, 'Planes desde', 70, '#fff', { w: 500 }), 30);
    s += pop(pr(t, at(li, 'veinte') - 0.2, at(li, 'veinte') + 0.2), 540, 450, T(540, 500, '$20/mes', 170, GOLD));
    const g = at(li, 'prueba'), pul = 1 + 0.03 * Math.sin(t * 6);
    s += pop(pr(t, g - 0.15, g + 0.25), 540, 690, `<g transform="translate(540,690) scale(${pul}) translate(-540,-690)">` + R(190, 600, 700, 180, 30, ROJO) + T(540, 680, 'Prueba GRATIS', 64) + T(540, 745, '15 días', 44, '#fff', { w: 500 }) + '</g>');
    const w = at(li, 'escríbenos');
    s += pop(pr(t, w - 0.1, w + 0.25), 540, 900, wsp(540, 900, 760, '+58 424-612-5408', 50));
    s += sube(pr(t, w + 0.2, w + 0.5), T(540, 1040, 'redcore360.com', 56), 20);
    return s;
  },
];
