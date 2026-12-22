// Dibujo real de Mi Tarjeta NFC (copiado de sumiago/assets/js/tarjeta-nfc.js)
const NEGRO='#0a0a0a',BLANCO='#ffffff',GRIS='#71717a',D={marca:true};
let qr=null;export const ponerQR=u=>{qr=new QRCode(document.createElement('div'),{text:u,width:64,height:64,correctLevel:QRCode.CorrectLevel.M})._oQRCode};
  /* ---------- color ---------- */
  function lum(h) {
    var c = [1, 3, 5].map(function (i) { var v = parseInt(h.substr(i, 2), 16) / 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); });
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2];
  }
  function contraste(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }
  function sobre(c) { return contraste(c, BLANCO) >= 3 ? BLANCO : NEGRO; }
  function legible(c, fondo) { return contraste(c, fondo) >= 2.6 ? c : (fondo === BLANCO ? NEGRO : BLANCO); }

  /* ---------- dibujo ---------- */
  function dibujar(d, lado, S, b) {
    var W = d.v ? 55 : 85, H = d.v ? 85 : 55;
    var cv = document.createElement('canvas');
    cv.width = Math.round((W + 2 * b) * S); cv.height = Math.round((H + 2 * b) * S);
    var x = cv.getContext('2d'), X = function (n) { return (n + b) * S; };
    var A = d.color;
    x.textBaseline = 'alphabetic';

    function rect(l, t, w, h, c) { x.fillStyle = c; x.fillRect(X(l), X(t), w * S, h * S); }
    function base(c) { x.fillStyle = c; x.fillRect(0, 0, cv.width, cv.height); }
    function poli(p, c) { x.fillStyle = c; x.beginPath(); p.forEach(function (q, i) { x[i ? 'lineTo' : 'moveTo'](X(q[0]), X(q[1])); }); x.closePath(); x.fill(); }
    function redondo(l, t, w, h, r) {
      x.beginPath(); x.moveTo(X(l + r), X(t));
      x.arcTo(X(l + w), X(t), X(l + w), X(t + h), r * S); x.arcTo(X(l + w), X(t + h), X(l), X(t + h), r * S);
      x.arcTo(X(l), X(t + h), X(l), X(t), r * S); x.arcTo(X(l), X(t), X(l + w), X(t), r * S); x.closePath();
    }
    function circ(cx, cy, r) { x.beginPath(); x.arc(X(cx), X(cy), r * S, 0, Math.PI * 2); }
    function fuente(t, p) { x.font = p + ' ' + (t * S) + 'px SgPoppins, Poppins, Arial, sans-serif'; }
    function ancho(s) { return x.measureText(s).width / S; }
    function texto(s, l, t, tam, p, c, al) { fuente(tam, p); x.fillStyle = c; x.textAlign = al || 'left'; x.fillText(s, X(l), X(t + tam * .8)); }
    function brillo(cx, cy, r, c, a) {
      var g = x.createRadialGradient(X(cx), X(cy), 0, X(cx), X(cy), r * S), k = [1, 3, 5].map(function (i) { return parseInt(c.substr(i, 2), 16); }).join(',');
      g.addColorStop(0, 'rgba(' + k + ',' + a + ')'); g.addColorStop(1, 'rgba(' + k + ',0)'); x.fillStyle = g; x.fillRect(0, 0, cv.width, cv.height);
    }
    function partir(s, w) {
      var out = [], l = '';
      s.split(' ').forEach(function (p) {
        while (ancho(p) > w && p.length > 1) { // palabra más larga que la línea
          if (l) { out.push(l); l = ''; }
          var n = p.length; while (n > 1 && ancho(p.slice(0, n)) > w) n--;
          out.push(p.slice(0, n)); p = p.slice(n);
        }
        var t = l ? l + ' ' + p : p;
        if (l && ancho(t) > w) { out.push(l); l = p; } else l = t;
      });
      if (l) out.push(l);
      return out;
    }
    /* Achica el texto hasta que quepa; si ni así cabe, corta con … */
    function ajustar(s, w, max, tam, min, p) {
      if (!s || max < 1) return { l: [], t: tam };
      var l;
      for (;; tam = Math.max(min, tam - .15)) {
        fuente(tam, p); l = partir(s, w);
        var roto = l.join(' ') !== s;
        if ((l.length <= max && !roto) || tam <= min) break;
      }
      if (l.length > max) { l = l.slice(0, max); var u = l[max - 1]; while (u && ancho(u + '…') > w) u = u.slice(0, -1); l[max - 1] = u.replace(/[\s.,;:]+$/, '') + '…'; }
      return { l: l, t: tam };
    }
    function imagen(im, l, t, w, h, forma, borde) {
      x.save();
      if (forma === 'redonda') circ(l + w / 2, t + h / 2, w / 2); else if (forma === 'llena') { x.beginPath(); x.rect(X(l), X(t), w * S, h * S); } else redondo(l, t, w, h, forma === 'completa' ? .01 : Math.min(w, h) * .14);
      x.save(); x.clip();
      if (im) {
        var e = forma === 'completa' ? Math.min(w / im.width, h / im.height) : Math.max(w / im.width, h / im.height), iw = im.width * e, ih = im.height * e;
        x.imageSmoothingQuality = 'high';
        x.drawImage(im, X(l + (w - iw) / 2), X(t + (h - ih) / 2), iw * S, ih * S);
      }
      x.restore();
      if (borde && forma !== 'completa') { x.lineWidth = .7 * S; x.strokeStyle = borde; x.stroke(); }
      x.restore();
    }
    function ondas(cx, cy, r, c) { // icono propio de "sin contacto"
      x.save(); x.strokeStyle = c; x.fillStyle = c; x.lineCap = 'round'; x.lineWidth = r * .17 * S;
      x.beginPath(); x.arc(X(cx - r * .62), X(cy), r * .15 * S, 0, 7); x.fill();
      [.5, .9, 1.3].forEach(function (k) { x.beginPath(); x.arc(X(cx - r * .62), X(cy), r * k * S, -.75, .75); x.stroke(); });
      x.restore();
    }
    function codigo(l, t, q) {
      x.fillStyle = BLANCO; redondo(l, t, q, q, 1.4); x.fill();
      if (!qr) return;
      var n = qr.getModuleCount(), m = q / (n + 8); // 4 módulos de zona de seguridad por lado
      x.fillStyle = '#000';
      for (var i = 0; i < n; i++) for (var j = 0; j < n; j++) if (qr.isDark(i, j)) {
        var x0 = Math.round(X(l + (j + 4) * m)), y0 = Math.round(X(t + (i + 4) * m));
        x.fillRect(x0, y0, Math.round(X(l + (j + 5) * m)) - x0, Math.round(X(t + (i + 5) * m)) - y0);
      }
    }
    function nfc(cx, cy, tinta, relleno) { // señal del frente: queda justo sobre el chip pegado atrás
      if (relleno) { circ(cx, cy, 4.7); x.fillStyle = relleno; x.fill(); ondas(cx, cy, 2.7, sobre(relleno)); }
      else ondas(cx, cy, 3.2, tinta);
      ['ACERCA TU', 'TELÉFONO', 'AQUÍ'].forEach(function (s, i) { texto(s, cx, cy + 6 + i * 2.75, 2.15, 700, tinta, 'center'); });
    }
    /* Nombre + descripción + contacto dentro de un bloque; nunca se sale de yMax */
    function bloque(o) {
      var cx = o.al === 'center' ? o.x + o.w / 2 : o.x, y = o.y, con = [d.tel, d.lugar, d.enlace].filter(Boolean);
      var hc = con.length ? con.length * 3.1 : 0;
      var n = ajustar(d.nombre, o.w1 || o.w, 1, o.tam, o.tam * .74, 700); // mejor en una línea; si no cabe, dos
      if (n.l.join(' ') !== d.nombre) n = ajustar(d.nombre, o.w1 || o.w, 2, o.tam, 2.8, 700);
      n.l.forEach(function (s) { texto(s, cx, y, n.t, 700, o.tinta, o.al); y += n.t * 1.12; });
      if (o.raya) { y += .9; rect(o.al === 'center' ? cx - 4.5 : o.x, y, 9, .7, o.raya); y += .7; }
      y += 1.3;
      if (o.desde) y = Math.max(y, o.desde); // la descripción empieza debajo del logo
      var libre = o.yMax - y - (o.aparte ? 0 : hc + (con.length ? 1 : 0));
      var e = ajustar(d.desc, o.w, Math.min(o.maxDesc || 4, Math.floor(libre / 3)), 2.45, 2.15, 400);
      e.l.forEach(function (s) { texto(s, cx, y, e.t, 400, o.gris, o.al); y += 3; });
      var c = o.aparte || { x: o.x, w: o.w, y: o.abajo ? o.yMax - hc : y + 1 };
      if (o.aparte) c.y = o.aparte.yMax - hc;
      con.forEach(function (s, i) {
        var t = ajustar(s, c.w - 2.2, 1, 2.35, 1.55, 500), yy = c.y + i * 3.1;
        if (!t.l.length) return;
        fuente(t.t, 500);
        var ini = o.al === 'center' ? cx - ancho(t.l[0]) / 2 - 1.1 : c.x;
        rect(ini, yy + .65, 1, 1, o.punto); texto(t.l[0], ini + 2.2, yy, t.t, 500, o.tinta, 'left');
      });
    }

    /* ---------- REVERSO ---------- */
    if (lado === 'reverso') {
      var fondo = d.modelo === 'premium' ? NEGRO : d.modelo === 'minimalista' ? BLANCO : A;
      base(fondo);
      if (d.modelo === 'premium') { brillo(d.v ? W / 2 : 20, d.v ? 63 : H / 2, 42, A, .5); }
      if (d.modelo === 'clasico') poli(d.v ? [[-3, -3], [58, -3], [58, 3], [-3, 0]] : [[88, -3], [82, -3], [84.5, 58], [88, 58]], NEGRO);
      if (d.modelo === 'comercial') poli(d.v ? [[-3, 88], [58, 88], [58, 44], [-3, 40]] : [[-3, -3], [36, -3], [40, 58], [-3, 58]], NEGRO);
      var ti = d.modelo === 'premium' ? BLANCO : d.modelo === 'minimalista' ? NEGRO : sobre(A);
      var zx = d.v ? W / 2 : 20, zy = d.v ? 62 : H / 2, zt = d.modelo === 'comercial' ? BLANCO : ti;
      circ(zx, zy, 15); x.globalAlpha = .12; x.fillStyle = zt; x.fill(); x.globalAlpha = 1;
      x.strokeStyle = zt; x.lineWidth = .4 * S; x.setLineDash([1.6 * S, 1.1 * S]); x.stroke(); x.setLineDash([]);
      ondas(zx, zy - 3.6, 4.2, d.modelo === 'minimalista' ? legible(A, BLANCO) : zt);
      texto('PEGA AQUÍ TU', zx, zy + 4, 2.3, 700, zt, 'center'); texto('ETIQUETA NFC', zx, zy + 7, 2.3, 700, zt, 'center');
      var tx = d.v ? W / 2 : 41, al = d.v ? 'center' : 'left', y = d.v ? 6.5 : 8;
      (d.v ? ['ACERCA TU', 'TELÉFONO AQUÍ'] : ['ACERCA TU', 'TELÉFONO', 'AQUÍ']).forEach(function (s) { texto(s, tx, y, d.v ? 5 : 5.4, 700, ti, al); y += d.v ? 5.7 : 5.9; });
      y += 1.6;
      ['1. Activa el NFC de tu teléfono', '2. Acércalo al círculo', '3. Abre mi perfil y escríbeme'].forEach(function (s) { texto(s, tx, y, 2.35, 500, ti, al); y += 3.4; });
      y += .6; texto('¿Sin NFC? Escanea el código QR', tx, y, 2.15, 400, ti, al);
      if (d.enlace) { var u = ajustar(d.enlace, d.v ? 45 : 39, 1, 2.5, 1.55, 700); texto(u.l[0], tx, d.v ? y + 4.2 : 45.6, u.t, 700, ti, al); }
      if (D.marca) texto('Hecho en Sumiago', d.v ? tx : 41, d.v ? 79.3 : 49, 1.75, 400, d.v && d.modelo === 'comercial' ? BLANCO : ti, al);
      return cv;
    }

    /* ---------- FRENTE ---------- */
    var qv = { x: 4.5, y: 55.5, q: 25 }, ini = (d.nombre.replace(/^@/, '')[0] || 'S').toUpperCase();
    if (d.modelo === 'premium') {
      base(NEGRO);
      brillo(d.v ? W / 2 : 10, -4, d.v ? 48 : 52, A, .42);
      poli([[W + 3, H + 3], [W + 3, H - 9], [W - 9, H + 3]], A);
      var claro = legible(A, NEGRO);
      if (d.v) {
        var yv = 7;
        if (d.foto) { imagen(d.foto, W / 2 - 10, 6, 20, 20, d.forma, claro); yv = 29.5; }
        bloque({ x: 5, y: yv, w: 45, yMax: 54, tam: 4.8, tinta: BLANCO, gris: '#d4d4d8', punto: claro, raya: claro, al: 'center' });
        codigo(qv.x, qv.y, qv.q); nfc(41.5, 63, BLANCO, A);
      } else {
        var yh = 7.5;
        if (d.foto) { imagen(d.foto, 6, 6, 16, 16, d.forma, claro); yh = 25; }
        bloque({ x: 6, y: yh, w: 43, yMax: 50.5, tam: 5, tinta: BLANCO, gris: '#d4d4d8', punto: claro, raya: claro, abajo: 1 });
        codigo(53.5, 5, 26); nfc(66.5, 37, BLANCO, A);
      }
    } else if (d.modelo === 'minimalista') {
      base(BLANCO);
      var fino = legible(A, BLANCO);
      if (d.v) {
        var ym = 7;
        if (d.foto) { imagen(d.foto, 5, 6, 13, 13, d.forma); ym = 22.5; }
        bloque({ x: 5, y: ym, w: 45, yMax: 53.5, tam: 5.6, tinta: NEGRO, gris: GRIS, punto: fino, raya: fino });
        codigo(3, qv.y, qv.q); nfc(41.5, 63, NEGRO);
      } else {
        bloque({ x: 6, y: 7, w: 45, yMax: d.foto ? 36 : 39, tam: 6, tinta: NEGRO, gris: GRIS, punto: fino, raya: fino, aparte: { x: d.foto ? 21 : 6, w: d.foto ? 31 : 45, yMax: 50 } });
        if (d.foto) imagen(d.foto, 6, 38, 12, 12, d.forma);
        codigo(55, 5, 26); nfc(68, 37, NEGRO);
      }
    } else if (d.modelo === 'comercial') {
      base(BLANCO);
      var p = d.v ? [-3, -3, 61, 31] : [-3, -3, 37, 61];
      rect(p[0], p[1], p[2], p[3], d.foto && d.forma === 'completa' ? '#f2f2f2' : A);
      if (d.foto && d.forma === 'completa') imagen(d.foto, d.v ? 4 : 3, 4, d.v ? 47 : 28, d.v ? 21 : 47, 'completa');
      else if (d.foto) imagen(d.foto, p[0], p[1], p[2], p[3], 'llena');
      else texto(ini, d.v ? W / 2 : 17, d.v ? 4 : 14, d.v ? 20 : 26, 700, sobre(A), 'center');
      var fuerte = legible(A, BLANCO);
      if (d.v) {
        rect(-3, 28, 61, 1.2, A);
        if (d.logo) { circ(43.5, 29, 7.2); x.fillStyle = BLANCO; x.fill(); imagen(d.logo, 38.7, 24.2, 9.6, 9.6, 'completa'); }
        bloque({ x: 5, y: 31.5, w: 45, w1: d.logo ? 30 : 45, desde: d.logo ? 37 : 0, yMax: 54.8, tam: 4.4, tinta: NEGRO, gris: GRIS, punto: fuerte, maxDesc: 2 });
        codigo(3, qv.y + .5, qv.q); nfc(41.5, 63, NEGRO, A);
      } else {
        rect(34, -3, 1.2, 61, A);
        if (d.logo) imagen(d.logo, 69.5, 4.5, 10.5, 10, 'completa');
        bloque({ x: 39, y: 5.5, w: 41, w1: d.logo ? 28 : 41, desde: d.logo ? 15.2 : 0, yMax: 31, tam: 4.5, tinta: NEGRO, gris: GRIS, punto: fuerte, maxDesc: 2 });
        codigo(37.5, 30.5, 21.5); nfc(71, 36.5, NEGRO, A);
      }
    } else { // clásico
      base(BLANCO);
      var rojo = legible(A, BLANCO);
      if (d.v) {
        poli([[-3, -3], [58, -3], [58, 13], [-3, 21]], NEGRO); poli([[-3, -3], [58, -3], [58, 10], [-3, 18]], A);
        var yc = 24;
        if (d.foto) { if (d.forma !== 'completa') { d.forma === 'redonda' ? circ(W / 2, 17, 11.2) : redondo(W / 2 - 11.2, 5.8, 22.4, 22.4, 3.4); x.fillStyle = BLANCO; x.fill(); } imagen(d.foto, W / 2 - 10, 7, 20, 20, d.forma); yc = 30.5; }
        bloque({ x: 5, y: yc, w: 45, yMax: 54.8, tam: 4.8, tinta: NEGRO, gris: GRIS, punto: rojo, al: 'center' });
        codigo(3, qv.y, qv.q); nfc(41.5, 63, NEGRO, A);
      } else {
        poli([[-3, -3], [9.5, -3], [4.5, 58], [-3, 58]], NEGRO); poli([[-3, -3], [7.5, -3], [2.5, 58], [-3, 58]], A);
        var yk = 8;
        if (d.foto) { imagen(d.foto, 12.5, 6, 17, 17, d.forma, d.forma === 'completa' ? null : A); yk = 26; }
        bloque({ x: 12.5, y: yk, w: 39, yMax: 50.5, tam: 4.8, tinta: NEGRO, gris: GRIS, punto: rojo, abajo: 1 });
        codigo(55, 5, 26); nfc(68, 37, NEGRO, A);
      }
    }
    return cv;
  }


export {dibujar};
