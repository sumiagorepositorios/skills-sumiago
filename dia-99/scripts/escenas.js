// Día 99: historia de una dropshipper que comparte paquetes de turismo con su enlace (historia de ejemplo).
const THEME = { final: true, acc: '#ef4444', chipBg: 'rgba(0,0,0,.55)',
  bgs: [['#64748b', '#334155'], ['#0ea5e9', '#075985'], ['#22c55e', '#166534'], ['#f59e0b', '#b45309'], ['#10b981', '#065f46'], ['#6366f1', '#312e81'],
        ['#ec4899', '#9d174d'], ['#f97316', '#9a3412'], ['#06b6d4', '#155e75'], ['#8b5cf6', '#5b21b6'], ['#14b8a6', '#115e59']] };
const KEY = new Set('negocio producto extra turismo comisión enlace whatsapp funcionó cuatro recomendado pagó dormida todos facebook tiktok telegram próximas regresiva enlace dos inventario oficina celular compartir gratis enlace'.split(' '));
const ROJO = '#ef4444', GOLD = '#facc15', VERDE = '#22c55e';
const LOGOI = (x, y, w) => `<image href="data:image/png;base64,${LOGO}" x="${x}" y="${y}" width="${w}" height="${w / 3}"/>`;
const emo = (x, y, e, fs) => `<text x="${x}" y="${y}" text-anchor="middle" font-size="${fs}">${e}</text>`;
function pill(cx, cy, w, h, fill, txt, fs, col = '#fff') { return R(cx - w / 2, cy - h / 2, w, h, h / 2, fill) + T(cx, cy + fs * 0.36, txt, fs, col); }
function bubble(x, y, w, lines, a, col = '#dcf8c6') {
  const h = lines.length * 46 + 30;
  let s = R(x, y, w, h, 22, col);
  lines.forEach((l, k) => { s += T(x + 24, y + 52 + k * 46, l, 32, '#111', { a: 'start', w: 500 }); });
  return sube(a, s, 30);
}
const at2 = (li, w, d = 0.2) => [at(li, w) - d, at(li, w) + d];
const ESC = [
  // 0 Sin negocio, sin producto, sin idea
  (t, li) => {
    let s = chip('Historia de ejemplo', pr(t, 0, 0.3));
    s += pop(pr(t, 0.1, 0.5), 540, 560, `<circle cx="540" cy="560" r="230" fill="rgba(255,255,255,.15)"/>` + emo(540, 650, '👩', 260) + emo(700, 700, '📱', 110));
    [['negocio', 'Sin negocio'], ['producto', 'Sin producto'], ['idea', 'Sin idea']].forEach(([w, n], k) => {
      const [a, b] = at2(li, w);
      s += pop(pr(t, a, b), 540, 900 + k * 130, pill(540, 900 + k * 130, 520, 100, 'rgba(0,0,0,.45)', '❌ ' + n, 44));
    });
    return s;
  },
  // 1 Marketplace › Turismo, paquete con comisión
  (t, li) => {
    let s = pop(pr(t, 0, 0.4), 540, 360, R(240, 290, 600, 160, 30, '#fff') + LOGOI(270, 295, 450));
    const [a, b] = at2(li, 'turismo');
    s += pop(pr(t, a, b), 540, 560, pill(540, 560, 680, 110, '#0e7490', '✈️ Turismo y viajes', 50));
    const [c, d] = at2(li, 'cartagena');
    s += pop(pr(t, c, d), 540, 900, R(170, 680, 740, 440, 30, '#fff') + R(170, 680, 740, 250, 30, '#0891b2') + emo(540, 860, '🏝️', 150) + T(210, 990, 'Plan Cartagena 4D/3N', 44, '#111', { a: 'start' }) + T(210, 1050, 'COP 1.200.000 por persona', 32, '#52525b', { a: 'start', w: 500 }));
    const [e, f] = at2(li, 'comisión');
    s += pop(pr(t, e, f), 540, 1230, pill(540, 1230, 620, 110, VERDE, '💰 10% por reserva', 50));
    return s;
  },
  // 2 Enlace al grupo de la familia
  (t, li) => {
    const [a, b] = at2(li, 'enlace');
    let s = pop(pr(t, a, b), 540, 360, pill(540, 360, 820, 110, '#fff', '🔗 sumiago.com/…/articulo?r=laura', 38, '#111'));
    const [c, d] = at2(li, 'whatsapp');
    s += pop(pr(t, c, d), 540, 780, card(150, 500, 780, 600, 34) + R(150, 500, 780, 110, 34, '#075e54') + T(200, 570, '👨‍👩‍👧 Familia ❤️', 42, '#fff', { a: 'start' }));
    s += bubble(200, 650, 680, ['¡Miren este plan a Cartagena! 🏝️', '🔗 sumiago.com/…?r=laura'], pr(t, d, d + 0.4));
    s += bubble(200, 820, 440, ['¡Qué lindo! 😍'], pr(t, d + 0.8, d + 1.2), '#fff');
    const [e, f] = at2(li, 'nada');
    s += pop(pr(t, e, f), 540, 1250, T(540, 1270, 'Nada más. 🤷‍♀️', 60, '#fff'));
    return s;
  },
  // 3 ¡Tu enlace funcionó! — 4 personas
  (t, li) => {
    let s = pop(pr(t, 0, 0.4), 540, 330, pill(540, 330, 560, 100, 'rgba(0,0,0,.4)', '📅 2 días después…', 44));
    const [a, b] = at2(li, 'aviso');
    s += sube(pr(t, a, b), R(110, 450, 860, 200, 34, '#fff') + R(150, 490, 120, 120, 26, VERDE) + emo(210, 575, '💰', 70) + T(300, 545, '¡Tu enlace funcionó!', 46, '#111', { a: 'start' }) + T(300, 600, 'Sumiago · ahora', 30, '#6b7280', { a: 'start', w: 500 }), -60);
    const [c, d] = at2(li, 'prima');
    s += pop(pr(t, c, d), 540, 860, emo(540, 920, '👩‍🦱', 200));
    const [e, f] = at2(li, 'cuatro');
    s += pop(pr(t, e, f), 540, 1150, pill(540, 1150, 640, 120, ROJO, '👥 Reservó para 4', 54));
    return s;
  },
  // 4 La agencia ve la recomendación y paga
  (t, li) => {
    let s = bubble(130, 320, 820, ['Hola, quiero reservar el plan', '"Cartagena 4D/3N" 🏝️', '👥 Personas: 4'], pr(t, 0, 0.4));
    const [a, b] = at2(li, 'recomendado');
    s += pop(pr(t, a, b), 540, 660, R(130, 590, 820, 140, 24, '#fef9c3', `stroke="${GOLD}" stroke-width="6"`) + T(540, 680, '🤝 Me lo recomendó: @laura', 44, '#111'));
    const p = at(li, 'pagó');
    for (let k = 0; k < 12; k++) { const tt = t - p - k * 0.12; if (tt > 0) s += emo(120 + (k * 89) % 860, 780 + ((tt * 420) % 600), '💵', 70); }
    s += pop(pr(t, p, p + 0.3), 540, 1250, pill(540, 1250, 640, 120, VERDE, '✅ ¡Comisión pagada!', 52));
    return s;
  },
  // 5 Mi enlace trabaja aunque duerma
  (t, li) => {
    const [a, b] = at2(li, 'entendí');
    let s = pop(pr(t, a, b), 540, 440, emo(540, 520, '💡', 220));
    const [c, d] = at2(li, 'enlace');
    for (let k = 0; k < 5; k++) s += pop(pr(t, c + k * 0.12, d + k * 0.12), 170 + k * 185, 760, `<circle cx="${170 + k * 185}" cy="760" r="70" fill="rgba(255,255,255,.2)" stroke="#fff" stroke-width="4"/>` + emo(170 + k * 185, 790, '🔗', 70), 0);
    const [e, f] = at2(li, 'dormida');
    s += pop(pr(t, e, f), 540, 1000, emo(430, 1060, '🌙', 130) + emo(640, 1060, '😴', 130));
    s += pop(pr(t, f, f + 0.3), 540, 1250, pill(540, 1250, 720, 110, '#111', '⚡ Tu enlace trabaja 24/7', 48));
    return s;
  },
  // 6 Comparte todos los días
  (t, li) => {
    const [a, b] = at2(li, 'todos');
    let s = pop(pr(t, a, b), 540, 320, T(540, 345, 'Todos los días', 80, GOLD));
    'LMMJVSD'.split('').forEach((d, k) => {
      const x = 150 + k * 130, on = t > at(li, 'todos') + 0.2 + k * 0.15;
      s += R(x - 52, 410, 104, 120, 20, on ? VERDE : 'rgba(0,0,0,.25)') + T(x, 470, d, 40) + (on ? T(x, 515, '✓', 34) : '');
    });
    [['estados', '💬', 'Estados', '#22c55e'], ['facebook', 'f', 'Facebook', '#1877f2'], ['grupos', '👥', 'Grupos', '#f59e0b'], ['tiktok', '♪', 'TikTok', '#111'], ['telegram', '➤', 'Telegram', '#229ed9']].forEach(([w, ic, n, c], k) => {
      const x = k < 3 ? 210 + k * 330 : 375 + (k - 3) * 330, y = k < 3 ? 720 : 1010, [p, q] = at2(li, w);
      s += pop(pr(t, p, q), x, y, `<circle cx="${x}" cy="${y}" r="95" fill="${c}" stroke="#fff" stroke-width="6"/>` + T(x, y + 30, ic, 84) + T(x, y + 150, n, 34));
    });
    return s;
  },
  // 7 Salidas próximas y cuenta regresiva
  (t, li) => {
    const a = 0, b = 0.4;
    let s = pop(pr(t, a, b), 540, 330, T(540, 355, '📅 Salidas próximas', 70));
    [['🏝️', 'Cartagena', 'En 3 días', '#0e7490'], ['🏔️', 'Eje Cafetero', 'En 5 días', '#15803d']].forEach(([e, n, f, c], k) => {
      const y = 450 + k * 300;
      s += sube(pr(t, a + 0.2 + k * 0.3, b + 0.4 + k * 0.3), R(150, y, 780, 250, 28, '#fff') + R(150, y, 250, 250, 28, c) + emo(275, y + 165, e, 110) + T(430, y + 105, n, 46, '#111', { a: 'start' }) + pill(560, y + 175, 230, 60, '#f59e0b', f, 30, '#111'), 40);
    });
    const [c, d] = at2(li, 'regresiva');
    s += pop(pr(t, c, d), 540, 1150, emo(540, 1200, '⏳', 140));
    const [e, f] = at2(li, 'rápido');
    s += pop(pr(t, e, f), 540, 1330, pill(540, 1330, 620, 100, ROJO, '¡Deciden rápido!', 48));
    return s;
  },
  // 8 Siempre con mi enlace
  (t, li) => {
    const [a, b] = [0.1, 0.5];
    let s = pop(pr(t, a, b), 540, 420, pill(540, 420, 860, 120, '#fff', '🔗 …/articulo?r=laura', 50, '#111'));
    if (t > b) s += `<rect x="${540 + 90}" y="365" width="260" height="110" rx="20" fill="none" stroke="${GOLD}" stroke-width="8"/>`;
    const [c, d] = at2(li, 'agencia');
    s += pop(pr(t, c, d), 540, 780, emo(540, 860, '🏢', 200));
    const [e, f] = at2(li, 'llegó');
    s += pop(pr(t, e, f), 540, 1120, pill(540, 1120, 760, 120, VERDE, '✓ Cliente de @laura', 52));
    return s;
  },
  // 9 Dos clientes diarios
  (t, li) => {
    const [a, b] = at2(li, 'dos');
    let s = pop(pr(t, a, b), 540, 420, T(540, 470, '2', 260, GOLD) + T(540, 560, 'clientes diarios', 64));
    s += pop(pr(t, b, b + 0.4), 540, 760, emo(400, 820, '🧑‍🤝‍🧑', 150) + emo(680, 820, '✅', 130));
    [['mío', 'Sin vender nada mío'], ['inventario', 'Sin inventario'], ['oficina', 'Sin oficina']].forEach(([w, n], k) => {
      const [p, q] = at2(li, w);
      s += pop(pr(t, p, q), 540, 990 + k * 120, pill(540, 990 + k * 120, 620, 96, 'rgba(0,0,0,.35)', '✓ ' + n, 42));
    });
    return s;
  },
  // 10 Solo un celular y ganas
  (t, li) => {
    const [a, b] = at2(li, 'agencia');
    let s = pop(pr(t, a, b), 540, 500, emo(540, 580, '🏢', 220) + `<line x1="380" y1="380" x2="700" y2="660" stroke="${ROJO}" stroke-width="22" stroke-linecap="round"/>`);
    const [c, d] = at2(li, 'celular');
    s += pop(pr(t, c, d), 380, 950, emo(380, 1020, '📱', 200));
    const [e, f] = at2(li, 'compartir');
    s += pop(pr(t, e - 0.3, f), 700, 950, emo(700, 1020, '❤️', 180));
    s += pop(pr(t, f, f + 0.3), 540, 1260, pill(540, 1260, 760, 100, '#fff', 'Un celular + ganas de compartir', 40, '#111'));
    return s;
  },
  // 11 Cierre
  (t, li) => {
    let s = R(0, 0, W, H, 0, '#b91c1c'); for (let i = 0; i < 24; i++) { const a0 = i / 24 * Math.PI * 2 + t * 0.15, a1 = a0 + Math.PI / 24; s += `<path d="M540 760 L${540 + Math.cos(a0) * 1600} ${760 + Math.sin(a0) * 1600} L${540 + Math.cos(a1) * 1600} ${760 + Math.sin(a1) * 1600}Z" fill="${i % 2 ? '#b91c1c' : '#e10600'}"/>`; }
    s += pop(pr(t, 0, 0.4), 540, 420, R(190, 320, 700, 220, 40, '#fff') + LOGOI(240, 330, 600));
    const c = at(li, 'crea'), pul = 1 + 0.045 * Math.sin(t * 6);
    s += pop(pr(t, c - 0.1, c + 0.3), 540, 720, `<g transform="translate(540,720) scale(${pul}) translate(-540,-720)">` + R(120, 640, 840, 160, 80, '#fff', 'stroke="#111" stroke-width="6"') + T(540, 745, 'CREAR CUENTA GRATIS', 66, '#e10600') + '</g>');
    const [a, b] = at2(li, 'busca');
    s += pop(pr(t, a, b), 540, 900, pill(540, 900, 760, 100, '#111', '🔎 Busca ✈️ Turismo y viajes', 42));
    const [e, f] = at2(li, 'comparte');
    s += pop(pr(t, e, f), 540, 1060, pill(540, 1060, 760, 100, '#fff', '🔗 Comparte tu primer enlace hoy', 40, '#111'));
    return s;
  },
];
