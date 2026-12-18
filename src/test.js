// Regressziós teszt kitalált adatokkal (valódi bérlap-adat nincs a tárolóban).
// Futtatás: node src/test.js  – minden sornak „OK”-nak kell lennie.
// Ha a számítás szándékosan változik, az elvárt értékeket frissíteni kell.
const {calcMonth, DEF, tdAvg} = require('./calc.js');
const S = {...DEF, kids: 1, alap: 600000};
function mk(y, m, nd, sched, mod, hrs = {}) { const a = []; for (let d = 1; d <= nd; d++) { const b = sched[d] || 'O'; a.push({y, m, d, base: b, code: mod[d] || b, hrs: hrs[d] || '', plus: 0}); } return a; }
const ok = (nev, kapott, vart) => console.log((String(kapott) === String(vart) ? 'OK   ' : 'HIBA ') + nev + ': ' + kapott + ' (elvárt ' + vart + ')');

const s1 = {}; [2,3,5,7,8,11,12,30].forEach(d => s1[d] = 'N'); [16,17,20,21,22,25,26].forEach(d => s1[d] = 'É');
ok('szabadság + túlóra pihenőnapon', calcMonth(11, mk(2027, 11, 30, s1, {2: 'SZ', 3: 'SZ', 13: 'TN'}), S, {td: 4800, jut: 0, keretora: 0, szp: 0, hmj: 0}).utal, 639047);

const s2 = {}; [3,4,5,8,9,27].forEach(d => s2[d] = 'É'); [13,14,17,18,19,22,23,28,31].forEach(d => s2[d] = 'N');
ok('rövidebb napok + teljesítménybér', calcMonth(7, mk(2027, 7, 31, s2, {28: 'SZ', 7: 'TN'}, {18: '06:42-18:00', 31: '06:00-17:01'}), S, {td: 4800, jut: 72000, keretora: 0, szp: 0, hmj: 0}).utal, 670875);

// távolléti díj = besorolási / a hónap ledolgozandó órái + (előző 6 hó du+éj+foly pótlék) / (előző 6 hó ledolgozott napjai × 12 óra)
const prev = [[250000,180],[240000,168],[260000,192],[180000,120],[255000,180],[230000,156]].map(([p, I]) => ({du: p, ej: 0, foly: 0, hours: {I}}));
ok('távolléti díj', (600000 / 180 + tdAvg(prev)).toFixed(4), '4754.0161');
