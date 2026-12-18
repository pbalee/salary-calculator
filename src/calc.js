// Ünnepnapok bármely évre (húsvét és pünkösd számítva)
const _hol = {};
function holSet(y) {
  if (_hol[y]) return _hol[y];
  const a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3);
  const h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451);
  const em = Math.floor((h + l - 7 * m + 114) / 31), ed = ((h + l - 7 * m + 114) % 31) + 1;
  const out = ['01-01', '03-15', '05-01', '08-20', '10-23', '11-01', '12-25', '12-26'].concat(y >= 2026 ? ['12-24'] : []).map(x => y + '-' + x); // dec. 24.: 2026. évi LXXII. tv.
  for (const off of [-2, 0, 1, 49, 50]) out.push(iso(y, em, ed + off));
  return (_hol[y] = new Set(out));
}
const HOL = { has: k => holSet(+String(k).slice(0, 4)).has(k) };
const pad = n => String(n).padStart(2, '0');
const iso = (y, m, d) => { const t = new Date(y, m - 1, d); return t.getFullYear() + '-' + pad(t.getMonth() + 1) + '-' + pad(t.getDate()); };
const rnd = x => Math.round(Number(x.toPrecision(12)));
const r2 = x => Math.round(Number((x * 100).toPrecision(12))) / 100;
const q4 = x => Math.round(x * 4) / 4;
const KB = [0, 133330, 266660, 440000]; // családi kedvezmény / gyermek, 2026–2027
const kedvAlap = s => { const k = Math.max(0, Math.floor(+s.kids || 0)); return +s.kedv > 0 ? +s.kedv : k * KB[Math.min(k, 3)]; };
const DEF = { name: '', shift: 'D', alap: 500000, td: '', kids: 0, kedv: '', nyp: 5, du: 26, ej: 49, foly: 12, tulPih: 100, tul: 50, unnep: 100, beteg: 70, tb: 18.5, szja: 15, oszto: 174,
  szpPct: 3.25, hmj: 150000, keretSz: 150,
  pay: { jut: [0, 12, 0, 12, 0, 0, 12, 0, 0, 12, 0, 0], keret: [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1], szp: [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0], hmj: [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] } };

function parseTime(t) {
  t = t.trim().replace(',', '.');
  if (t.includes(':')) { const [h, m] = t.split(':'); return (+h || 0) + (+m || 0) / 60; }
  return parseFloat(t);
}
// returns [S,T] offsets from shift start (06 or 18)
function span(entry, isE) {
  const e = (entry || '').trim();
  if (!e) return [0, 12];
  const mod = (x, n) => ((x % n) + n) % n;
  if (e.includes('-')) {
    const [a, b] = e.split('-').map(parseTime);
    if (isNaN(a) || isNaN(b)) return [0, 12];
    const S = mod(a - (isE ? 18 : 6), 24), T = S + mod(b - a, 24);
    return [+S.toFixed(4), +T.toFixed(4)];
  }
  const h = parseTime(e);
  return isNaN(h) ? [0, 12] : [0, Math.max(0, Math.min(24, +h.toFixed(4)))];
}

// days: [{y,m,d,base,code,hrs,plus}] ; set: settings ; ext: {td, egyb, egyl, jut?(Ft), keretora?, szp?, hmj?}
function calcMonth(month, days, set, ext, diffs) {
  let H = 0, I = 0, J = 0, K = 0, L = 0, M = 0, N = 0, O = 0, P = 0, R = 0;
  for (const x of days) {
    const c = x.code, isN = c === 'N' || c === 'TN', isE = c === 'É' || c === 'TÉ';
    if (x.base === 'N' || x.base === 'É') H += 12;
    if (c === 'N' || c === 'É') I += 12;
    const [S, T] = (isN || isE) ? span(x.hrs, isE) : [0, 0], h = T - S;
    const ov = (a, b) => Math.max(0, Math.min(T, b) - Math.max(S, a));
    const h0 = HOL.has(iso(x.y, x.m, x.d)) ? 1 : 0, h1 = HOL.has(iso(x.y, x.m, x.d + 1)) ? 1 : 0;
    if (c === 'N' || c === 'É') J += h;
    if (c === 'SZ') K += 12;
    if (c === 'B') L += 12;
    if (c === 'TN' || c === 'TÉ') M += h;
    N += +x.plus || 0;
    O += isN ? ov(8, 12) : isE ? ov(0, 4) : 0;
    P += isE ? ov(4, 12) : 0;
    R += isN ? h * h0 : isE ? ov(0, 6) * h0 + ov(6, 12) * h1 : 0;
  }
  const Q = J + M, s = set, p = v => (+v || 0) / 100, a = +s.alap || 0;
  const pora = rnd(a / s.oszto), oraber = H > 0 ? rnd(a / H) : 0;
  // távolléti díj: kézi érték, vagy automatikusan: besorolási bér / havi ledolgozandó óra + előző 6 hónap pótlékátlaga
  const tdBase = H > 0 ? a / H : a / s.oszto;
  const td = +ext.td || +s.td || (ext.tdAvg != null ? tdBase + ext.tdAvg : 0);
  const mi = month - 1;
  const r = {};
  r.alap = H > 0 ? rnd(a * I / H) : 0;
  r.szab = rnd(K * td);
  r.beteg = rnd(L * td * p(s.beteg));
  r.rendk = rnd((M + N) * oraber);
  r.tulpih = rnd(M * pora * p(s.tulPih));
  r.tul = rnd(N * pora * p(s.tul));
  r.du = rnd(r2(O) * q4(pora * p(s.du)));
  r.ej = rnd(r2(P) * q4(pora * p(s.ej)));
  r.foly = rnd(r2(Q) * q4(pora * p(s.foly)));
  r.unnep = rnd(r2(R) * q4(pora * p(s.unnep)));
  r.nyp = rnd(a * p(s.nyp));
  r.jut = ext.jut != null ? ext.jut : rnd(a * p(s.pay.jut[mi]));
  let ko = 0;
  if (ext.keretora != null) ko = ext.keretora;
  else if (s.pay.keret[mi] && diffs) { for (let k = Math.max(0, mi - 2); k <= mi; k++) ko += diffs[k]; ko = Math.max(0, ko); }
  r.keret = rnd(ko * pora * p(s.keretSz));
  r.szp = ext.szp != null ? ext.szp : (s.pay.szp[mi] ? rnd(a * 12 * p(s.szpPct)) : 0);
  r.hmj = ext.hmj != null ? ext.hmj : (s.pay.hmj[mi] ? (+s.hmj || 0) : 0);
  r.egyb = +ext.egyb || 0;
  const NR = r.jut + r.keret + r.szp + r.hmj + r.egyb;
  r.brutto = ['alap', 'szab', 'beteg', 'rendk', 'tulpih', 'tul', 'du', 'ej', 'foly', 'unnep', 'nyp'].reduce((t, k) => t + r[k], 0) + NR;
  const tb = p(s.tb), sz = p(s.szja), K0 = kedvAlap(s);
  r.tbr = rnd((r.brutto - NR) * tb); r.tbnr = rnd(NR * tb);
  r.kedvE = Math.min(K0, r.brutto);
  const Rd = r.brutto - r.nyp - NR;
  r.szja = rnd(Math.max(0, Rd - K0) * sz) + rnd(Math.max(0, r.nyp + NR - Math.max(0, K0 - Rd)) * sz);
  r.jk = Math.min(r.tbr + r.tbnr, rnd((K0 - r.kedvE) * sz));
  r.nypnet = rnd(r.nyp * (1 - tb - sz));
  r.egyl = +ext.egyl || 0;
  r.levon = r.tbr + r.tbnr - r.jk + r.szja + r.nypnet + r.egyl;
  r.utal = r.brutto - r.levon;
  r.hours = { H, I, J, K, L, M, N, O, P, Q, R, ko, pora, oraber, td, tdAuto: ext.tdAvg != null ? tdBase + ext.tdAvg : null };
  return r;
}
// pótlékátlag (Ft/óra): az előző 6 hónap délutáni + éjszakai + folytonos pótléka ÷ az alatt ledolgozott beosztás szerinti órák (12 óra/nap, túlóra és szabadság nélkül)
// (2026-os bérlapokkal forintra ellenőrizve: júl., aug., nov.)
function tdAvg(prev) {
  let p = 0, h = 0;
  for (const r of prev) { p += r.du + r.ej + r.foly; h += r.hours.I; }
  return h > 0 ? p / h : 0;
}
if (typeof module !== 'undefined') module.exports = { calcMonth, tdAvg, DEF, span, kedvAlap };
