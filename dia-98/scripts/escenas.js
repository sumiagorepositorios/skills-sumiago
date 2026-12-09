// Landing Turismo: video explicativo y cerrador para agencias y emprendedores de turismo.
const THEME = { bg: '#0f0708', glow1: '#9f1239', glow2: '#0e7490', acc: '#ef4444', chipBg: 'rgba(60,10,14,.92)', final: true,
  bgs: [['#7c3aed', '#4c1d95'], ['#f97316', '#9a3412'], ['#ef4444', '#991b1b'], ['#14b8a6', '#115e59'], ['#0ea5e9', '#075985'], ['#22c55e', '#166534'], ['#6366f1', '#312e81'], ['#ec4899', '#831843'], ['#8b5cf6', '#5b21b6'], ['#06b6d4', '#155e75'], ['#3b82f6', '#1e3a8a'], ['#10b981', '#065f46']] };
const KEY = new Set('cupos cuentagotas gratis turismo destino fechas cupos incluye salidas regresiva toque whatsapp mejor internacional comunidad comisión personalizado cien sueldos vendes recomendó verificado confianza visibilidad reservas riesgo cuenta paquete sumiago'.split(' '));
const ROJO = '#ef4444', GOLD = '#facc15', GRIS = '#a1a1aa', VERDE = '#22c55e', AZUL = '#38bdf8';
const LOGOI = (x, y, w) => `<image href="data:image/png;base64,${LOGO}" x="${x}" y="${y}" width="${w}" height="${w / 3}"/>`;
const emo = (x, y, e, fs) => `<text x="${x}" y="${y}" text-anchor="middle" font-size="${fs}">${e}</text>`;
function pill(cx, cy, w, h, fill, txt, fs, col = '#fff') { return R(cx - w / 2, cy - h / 2, w, h, h / 2, fill) + T(cx, cy + fs * 0.36, txt, fs, col); }
function bubble(x, y, w, lines, a, der) {
  const h = lines.length * 46 + 30;
  let s = R(x, y, w, h, 22, der ? '#dcf8c6' : '#ffffff');
  lines.forEach((l, k) => { s += T(x + 24, y + 52 + k * 46, l, 32, '#111', { a: 'start', w: 500 }); });
  return sube(a, s, 30);
}
const ESC = [
  // 0 ¿Tienes una agencia…? Cupos vacíos
  (t, li) => {
    let s = chip('¿Agencia de viajes?', pr(t, 0, 0.3));
    s += pop(pr(t, 0.2, 0.6), 540, 380, emo(540, 430, '🚌', 150));
    const c = at(li, 'cupos'), llenos = [0, 5, 11];
    let g = card(150, 520, 780, 640, 30);
    for (let k = 0; k < 20; k++) {
      const x = 230 + (k % 5) * 150, y = 600 + Math.floor(k / 5) * 140, on = llenos.includes(k);
      const a = pr(t, 0.6 + k * 0.05, 0.9 + k * 0.05);
      g += `<g opacity="${a}">` + R(x - 50, y - 40, 100, 100, 20, on ? VERDE : 'rgba(255,255,255,.08)', `stroke="${on ? VERDE : 'rgba(255,255,255,.2)'}" stroke-width="3"`) + emo(x, y + 32, on ? '🧑' : '💺', 58) + '</g>';
    }
    s += pop(pr(t, 0.4, 0.8), 540, 840, g);
    s += pop(pr(t, c - 0.1, c + 0.3), 540, 1270, pill(540, 1270, 560, 110, ROJO, '3 de 20 cupos 😟', 52));
    return s;
  },
  // 1 Redes, publicidad, cuentagotas
  (t, li) => {
    let s = '';
    let ph = R(220, 300, 640, 420, 26, '#fff') + R(220, 300, 640, 260, 26, '#0e7490') + emo(540, 470, '🏝️', 150) + T(250, 610, 'Plan Cartagena 4D/3N', 36, '#111', { a: 'start' }) + T(250, 670, '❤️ 2    💬 0', 34, '#6b7280', { a: 'start', w: 500 });
    s += pop(pr(t, 0, 0.4), 540, 510, ph);
    const p = at(li, 'pagas');
    s += pop(pr(t, p - 0.1, p + 0.3), 300, 870, pill(300, 870, 380, 100, '#7f1d1d', '📢 Publicidad', 42) + T(300, 990, '−$$$', 80, '#fff'));
    const g = at(li, 'cuentagotas');
    let dr = '';
    for (let k = 0; k < 3; k++) { const tt = (t - g + k * 0.6) % 1.8; if (t > g - 0.2 && tt > 0) dr += `<path transform="translate(780,${840 + tt * 220})" d="M0 -30 C 18 0 22 14 0 26 C -22 14 -18 0 0 -30Z" fill="${AZUL}" opacity="${1 - tt / 1.8}"/>`; }
    s += pop(pr(t, g - 0.4, g), 780, 900, R(680, 800, 200, 40, 20, 'rgba(255,255,255,.15)') + dr + T(780, 1200, '1 reserva…', 44, GRIS, { w: 500 }));
    return s;
  },
  // 2 Sumiago Marketplace › Turismo y viajes, gratis
  (t, li) => {
    let s = pop(pr(t, 0, 0.45), 540, 470, R(190, 370, 700, 220, 40, '#fff') + LOGOI(240, 380, 600));
    const tu = at(li, 'turismo');
    s += pop(pr(t, tu - 0.2, tu + 0.2), 540, 720, pill(540, 720, 760, 120, '#0e7490', '✈️ Turismo y viajes', 56));
    s += sube(pr(t, at(li, 'marketplace') - 0.2, at(li, 'marketplace') + 0.2), T(540, 850, 'en el Marketplace', 50, GRIS, { w: 500 }), 25);
    const g = at(li, 'gratis');
    const sc = 1 + 0.05 * Math.sin(t * 7);
    s += pop(pr(t, g - 0.1, g + 0.3), 540, 1030, `<g transform="translate(540,1030) scale(${sc}) translate(-540,-1030)">` + T(540, 1080, 'GRATIS', 170, GOLD) + '</g>');
    return s;
  },
  // 3 Ficha del paquete
  (t, li) => {
    let s = chip('Tu paquete en 1 minuto', pr(t, 0, 0.3));
    s += pop(pr(t, 0.05, 0.4), 540, 770, card(110, 280, 860, 1000, 34));
    const fila = (y, w, k, v) => sube(pr(t, at(li, w) - 0.25, at(li, w) + 0.1), T(170, y, k, 32, GRIS, { a: 'start', w: 500 }) + T(170, y + 52, v, 46, '#fff', { a: 'start' }), 25);
    s += fila(360, 'destino', '📍 Destino', 'Cartagena');
    s += fila(500, 'fechas', '📅 Fechas', '15 dic → 18 dic');
    s += fila(640, 'días', '🕒 Duración', '4 días / 3 noches');
    s += fila(780, 'cupos', '👥 Cupos', '20 disponibles');
    const inc = at(li, 'incluye');
    s += sube(pr(t, inc - 0.25, inc), T(170, 920, '✅ Incluye', 32, GRIS, { a: 'start', w: 500 }), 20);
    ['Hospedaje', 'Desayunos', 'Traslados', 'Tours', 'Seguro'].forEach((n, k) => {
      const x = 170 + (k % 3) * 260, y = 990 + Math.floor(k / 3) * 100, w = n.length * 22 + 70;
      s += pop(pr(t, inc + k * 0.15, inc + 0.3 + k * 0.15), x + w / 2, y, pill(x + w / 2, y, w, 76, 'rgba(34,197,94,.2)', '✓ ' + n, 32, '#bbf7d0'), 10);
    });
    return s;
  },
  // 4 Salidas próximas
  (t, li) => {
    let s = sube(pr(t, 0, 0.3), T(540, 320, '📅 Salidas próximas', 70), 25);
    const cards = [['15', 'DIC', 'En 6 días', '🏝️', 'Cartagena', '#0e7490', true], ['22', 'DIC', 'En 13 días', '🏔️', 'Eje Cafetero', '#15803d', false], ['5', 'ENE', 'En 27 días', '🌊', 'San Andrés', '#1d4ed8', false]];
    const slide = 60 * Math.sin(t * 0.8);
    cards.forEach(([d, m, f, e, n, c, pronto], k) => {
      const y = 420 + k * 300, a = pr(t, 0.3 + k * 0.35, 0.7 + k * 0.35);
      s += sube(a, `<g transform="translate(${k % 2 ? slide : -slide},0)">` + R(140, y, 800, 260, 28, '#fff') + R(140, y, 280, 260, 28, c) + emo(280, y + 175, e, 120) +
        R(160, y + 18, 96, 92, 16, ROJO) + T(208, y + 64, d, 44) + T(208, y + 98, m, 24) +
        T(450, y + 100, n, 48, '#111', { a: 'start' }) + T(450, y + 155, '4 días / 3 noches', 30, '#52525b', { a: 'start', w: 500 }) +
        pill(560, y + 210, 220, 56, pronto ? '#f59e0b' : '#18181b', f, 26, pronto ? '#111' : '#fff') + '</g>', 40);
    });
    const r = at(li, 'regresiva');
    s += pop(pr(t, r - 0.1, r + 0.3), 540, 1340, pill(540, 1340, 640, 90, ROJO, '⏳ ¡Últimos cupos!', 44));
    return s;
  },
  // 5 Reservar por WhatsApp
  (t, li) => {
    let s = chip('Reserva en 1 toque', pr(t, 0, 0.3));
    const tq = at(li, 'toque'), pr2 = t > tq && t < tq + 0.25 ? 0.93 : 1;
    s += pop(pr(t, 0.2, 0.5), 540, 400, `<g transform="translate(540,400) scale(${pr2}) translate(-540,-400)">` + wsp(540, 400, 720, 'Reservar por WhatsApp', 46) + '</g>');
    if (t > tq) s += `<circle cx="760" cy="420" r="${30 + 60 * pr(t, tq, tq + 0.5)}" fill="none" stroke="#fff" stroke-width="6" opacity="${1 - pr(t, tq, tq + 0.5)}"/>`;
    const w = at(li, 'whatsapp');
    s += bubble(130, 540, 820, ['Hola, quiero reservar el plan', '"Cartagena 4D/3N" 🏝️'], pr(t, w - 0.2, w + 0.2), true);
    s += bubble(130, 720, 820, ['📅 Fecha: 15 dic 2026'], pr(t, at(li, 'fecha') - 0.2, at(li, 'fecha') + 0.2), true);
    s += bubble(130, 840, 820, ['👥 Personas: 4'], pr(t, at(li, 'personas') - 0.2, at(li, 'personas') + 0.2), true);
    s += bubble(130, 960, 820, ['💰 COP 1.200.000 por persona'], pr(t, at(li, 'paquete') - 0.2, at(li, 'paquete') + 0.2), true);
    s += pop(pr(t, at(li, 'quiere'), at(li, 'quiere') + 0.3), 540, 1200, T(540, 1220, '¡Cliente listo para pagar! 💸', 50, GOLD));
    return s;
  },
  // 6 Red social de negocios internacional
  (t, li) => {
    let s = sube(pr(t, 0, 0.3), T(540, 300, 'LO MEJOR 🔥', 80, GOLD), 25);
    const m = at(li, 'sumiago');
    s += pop(pr(t, m - 0.2, m + 0.2), 540, 760, `<circle cx="540" cy="760" r="170" fill="#fff"/>` + LOGOI(400, 713, 280));
    const pais = ['🇨🇴', '🇻🇪', '🇲🇽', '🇪🇸', '🇵🇪', '🇺🇸', '🇦🇷', '🇨🇱'], i = at(li, 'internacional');
    pais.forEach((f, k) => {
      const an = k / pais.length * Math.PI * 2 + t * 0.25, x = 540 + Math.cos(an) * 360, y = 760 + Math.sin(an) * 360, a = pr(t, i - 0.4 + k * 0.08, i - 0.1 + k * 0.08);
      if (a > 0) s += `<line x1="540" y1="760" x2="${x}" y2="${y}" stroke="${ROJO}" stroke-width="4" opacity="${a * 0.7}" stroke-dasharray="10 10"/>` + pop(a, x, y, `<circle cx="${x}" cy="${y}" r="62" fill="#1f1f23" stroke="#fff" stroke-width="3"/>` + emo(x, y + 26, f, 70), 0);
    });
    s += pop(pr(t, i - 0.1, i + 0.3), 540, 1260, pill(540, 1260, 920, 100, ROJO, 'RED SOCIAL DE NEGOCIOS INTERNACIONAL', 36));
    return s;
  },
  // 7 Comisión y redes
  (t, li) => {
    const c = at(li, 'comisión');
    let s = pop(pr(t, c - 0.2, c + 0.2), 540, 360, pill(540, 360, 620, 130, VERDE, '💰 10% por reserva', 56));
    const redes = [['facebook', 'f', '#1877f2'], ['whatsapp', '✆', '#22c55e'], ['telegram', '➤', '#229ed9'], ['tiktok', '♪', '#111']];
    redes.forEach(([w, ic, col], k) => {
      const x = 200 + k * 227, a = at(li, w);
      s += pop(pr(t, a - 0.2, a + 0.15), x, 640, `<circle cx="${x}" cy="640" r="90" fill="${col}" stroke="#fff" stroke-width="5"/>` + T(x, 672, ic, 90));
    });
    const p = at(li, 'comparte') + 0.6;
    ['ana', 'luis', 'caro'].forEach((n, k) => {
      const y = 860 + k * 130;
      s += sube(pr(t, p - 0.6 + k * 0.2, p - 0.2 + k * 0.2), R(130, y, 820, 100, 50, 'rgba(255,255,255,.08)', 'stroke="rgba(255,255,255,.2)" stroke-width="2"') + T(170, y + 63, '🔗 sumiago.com/…/articulo?r=' + n, 36, '#e5e7eb', { a: 'start', w: 500 }), 30);
    });
    return s;
  },
  // 8 Cien vendedores
  (t, li) => {
    const c = at(li, 'cien'), n = Math.max(1, Math.round(100 * eo(pr(t, c - 0.3, c + 1.2))));
    let s = T(540, 360, n + (n > 1 ? ' vendedores' : ' vendedor'), 90, GOLD);
    let g = '';
    for (let k = 0; k < Math.min(n, 100); k++) { const x = 175 + (k % 10) * 81, y = 460 + Math.floor(k / 10) * 66; g += `<circle cx="${x}" cy="${y}" r="24" fill="${['#ef4444', '#3b82f6', '#22c55e', '#f59e0b', '#a855f7'][k % 5]}"/>`; }
    s += g;
    const su = at(li, 'sueldos');
    s += pop(pr(t, su - 0.1, su + 0.3), 540, 1170, pill(540, 1170, 600, 100, '#18181b', '🚫 Sin pagar sueldos', 44));
    const v = at(li, 'vendes');
    s += pop(pr(t, v - 0.3, v + 0.1), 540, 1300, T(540, 1320, 'Solo ganan cuando tú vendes', 48, VERDE));
    return s;
  },
  // 9 Quién te recomendó
  (t, li) => {
    let s = chip('Sabes quién te ayudó', pr(t, 0, 0.3));
    s += bubble(130, 380, 820, ['Hola, quiero reservar el plan', '"Cartagena 4D/3N" 🏝️', '👥 Personas: 4'], pr(t, 0.2, 0.5), true);
    const r = at(li, 'recomendó'), a = pr(t, r - 0.2, r + 0.2);
    s += pop(a, 540, 760, R(130, 690, 820, 140, 24, '#fef9c3', `stroke="${GOLD}" stroke-width="6"`) + T(540, 780, '🤝 Me lo recomendó: @ana', 46, '#111'));
    if (a > 0) s += `<circle cx="540" cy="760" r="${460 + 20 * Math.sin(t * 5)}" fill="none" stroke="${GOLD}" stroke-width="4" opacity=".35"/>`;
    const p = at(li, 'pagarle');
    s += pop(pr(t, p - 0.2, p + 0.2), 540, 1060, pill(540, 1060, 640, 110, VERDE, '💸 Le pagas a @ana', 50));
    return s;
  },
  // 10 Sello verificado
  (t, li) => {
    const v = at(li, 'verificado');
    let s = pop(pr(t, 0.1, 0.5), 540, 640, `<path d="M540 380 L780 470 V640 C780 790 680 880 540 930 C400 880 300 790 300 640 V470 Z" fill="#0284c7" stroke="#fff" stroke-width="10"/>` + emo(540, 720, '✈️', 170));
    s += pop(pr(t, v - 0.2, v + 0.2), 540, 1050, pill(540, 1050, 900, 120, '#e0f2fe', '✓ Agente de turismo verificado', 46, '#075985'));
    const c = at(li, 'confianza');
    s += sube(pr(t, c - 0.2, c + 0.2), T(540, 1230, 'Confianza desde el primer mensaje', 46, '#e5e7eb', { w: 500 }), 25);
    return s;
  },
  // 11 Más visibilidad, más reservas, sin riesgo
  (t, li) => {
    let s = '';
    [['visibilidad', '👀', 'Más visibilidad', '#fff'], ['reservas', '📈', 'Más reservas', GOLD], ['riesgo', '🛡️', 'Sin riesgo', '#fff']].forEach(([w, e, n, c], k) => {
      const a = at(li, w), y = 380 + k * 280;
      s += sube(pr(t, a - 0.25, a + 0.1), card(130, y, 820, 220, 30) + emo(250, y + 145, e, 110) + T(360, y + 130, n, 64, c, { a: 'start' }), 40);
    });
    const sp = at(li, 'solo');
    s += pop(pr(t, sp - 0.1, sp + 0.3), 540, 1290, T(540, 1310, 'Pagas comisión solo si vendes', 46, '#fff'));
    return s;
  },
  // 12 Cierre: crea tu cuenta gratis
  (t, li) => {
    const sb = (k) => { let r = ''; for (let i = 0; i < 24; i++) { const a0 = i / 24 * Math.PI * 2 + t * 0.15, a1 = a0 + Math.PI / 24; r += `<path d="M540 760 L${540 + Math.cos(a0) * 1600} ${760 + Math.sin(a0) * 1600} L${540 + Math.cos(a1) * 1600} ${760 + Math.sin(a1) * 1600}Z" fill="${i % 2 ? '#b91c1c' : '#e10600'}"/>`; } return r; };
    let s = sb();
    s += pop(pr(t, 0, 0.4), 540, 420, R(190, 320, 700, 220, 40, '#fff') + LOGOI(240, 330, 600));
    const c = at(li, 'crea'), pul = 1 + 0.045 * Math.sin(t * 6);
    s += pop(pr(t, c - 0.1, c + 0.3), 540, 720, `<g transform="translate(540,720) scale(${pul}) translate(-540,-720)">` + R(120, 640, 840, 160, 80, '#fff', 'stroke="#111" stroke-width="6"') + T(540, 745, 'CREAR CUENTA GRATIS', 66, '#e10600') + '</g>');
    const p = at(li, 'publica');
    s += pop(pr(t, p - 0.1, p + 0.3), 540, 900, pill(540, 900, 820, 100, '#111', '✈️ Publica tu primer paquete hoy', 44));
    const l = at(li, 'llene');
    s += pop(pr(t, l - 0.2, l + 0.2), 540, 1060, pill(540, 1060, 760, 100, '#fff', '👥 La comunidad llena tus cupos', 42, '#111'));
    const b = 1180 + 30 * Math.abs(Math.sin(t * 4));
    if (t > l) s += `<path d="M500 ${b} L580 ${b} L540 ${b + 60}Z" fill="#fff"/>`;
    return s;
  },
];
