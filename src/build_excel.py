import re, os, datetime as dt, calendar
EV = int(os.environ.get('EV', '2027'))
OUT = os.environ.get('OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'excel', 'Berkalkulator.xlsx'))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.comments import Comment

# ---------- beosztás beolvasása ----------
HERE = os.path.dirname(os.path.abspath(__file__))
lines = [l for l in open(os.path.join(HERE, 'beosztas-2027.txt'), encoding='utf-8') if re.match(r'^\s*[ABCD]\s', l)]
assert len(lines) == 48
sched = {}  # (shift, date) -> code
diffs = {}
for i, l in enumerate(lines):
    m = i // 4 + 1
    parts = l.split()
    shift = parts[0]
    codes = parts[1:-2]
    tot = int(parts[-2]); diffs[(shift, m)] = int(parts[-1])
    ndays = calendar.monthrange(2027, m)[1]
    assert len(codes) == ndays, (m, shift, len(codes))
    assert sum(12 for c in codes if c in 'NÉ') == tot, (m, shift)
    for d, c in enumerate(codes, 1):
        sched[(shift, dt.date(2027, m, d))] = c

base27 = dt.date(2027, 1, 1)
pat = {sh: ''.join(sched[(sh, base27 + dt.timedelta(i))] for i in range(28)) for sh in 'ABCD'}
d = dt.date(2026, 1, 1)
while d.year == 2026:
    for sh in 'ABCD': sched[(sh, d)] = pat[sh][(d - base27).days % 28]
    d += dt.timedelta(1)
for sh in 'ABCD':
    for m in range(1, 13): diffs[(sh, m, 2026)] = 0; diffs[(sh, m, 2027)] = diffs[(sh, m)]

F = 'Arial'
def font(**k): return Font(name=F, **k)
YEL = PatternFill('solid', fgColor='FFFF99')
HEAD = PatternFill('solid', fgColor='1F4E78')
GREY = PatternFill('solid', fgColor='EDEDED')
WEEKEND = PatternFill('solid', fgColor='F2F2F2')
thin = Side(style='thin', color='BFBFBF')
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
FT = '#,##0" Ft";-#,##0" Ft";"-"'
HR = '0;-0;""'

MONTHS = ['Január', 'Február', 'Március', 'Április', 'Május', 'Június', 'Július', 'Augusztus', 'Szeptember', 'Október', 'November', 'December']
wb = Workbook()

# ---------- Útmutató ----------
u = wb.active; u.title = 'Útmutató'
guide = [
    ('Bérkalkulátor – folyamatos 12 órás munkarend, bármely évre', True),
    ('Verzió: 1.0.30 (az alkalmazás v1.0.30-as verziójával azonos számítás) – egy személyre: mindenki a saját példányát vezeti.', False),
    ('Letöltés és leírás: https://github.com/pbalee/salary-calculator – ott van az Android-, Windows- és Arch Linux-alkalmazás is.', False),
    ('', False),
    ('1. A „Beállítások” lapon töltsd ki a sárga cellákat: ÉV, műszak (A/B/C/D), besorolási bér, gyermekek száma, éves szabadság. A távolléti díjat üresen hagyhatod – magától számolja.', False),
    ('   Minden évhez külön fájlt használj: „Mentés másként” pl. Berkalkulator_2028.xlsx, és abban írd át az évet.', False),
    ('2. A havi lapokon (01 Január … 12 December) a beosztás a kiválasztott évre és műszakra automatikusan jön („Beosztás” oszlop).', False),
    ('   A beosztás a 2027-es hivatalos beosztás 28 napos ciklusa, bármely évre; műszakcserét a „Módosítás” oszlopban írj át. Az ünnepnapokat is magától tudja.', False),
    ('3. Ha eltérés van, a „Módosítás” sárga oszlopba írd be a kódot – ez felülírja a beosztást.', False),
    ('4. Ha nem 12 órát dolgoztál, az „Óra, ha nem 12” sárga oszlopba írd: pl. 10  vagy  10:30 (korábbi távozásnak veszi),', False),
    ('   vagy pontos időszakkal: 06:42-18:00 (késés), 18:00-03:30 (éjszakás, korábbi távozás) – így a pótlékokat is pontosan bontja.', False),
    ('   A bérlapod szerint a rövidebb nap az alapbért nem csökkenti, csak a műszakpótlékokat; túlóránál (TN/TÉ) a teljes túlórát is.', False),
    ('5. Műszak előtti/utáni túlórát órában a „Túlóra +óra” oszlopba írd.', False),
    ('6. A jobb oldali dobozban látod a bérlap szerinti tételeket és a várható UTALÁST.', False),
    ('7. A távolléti díjat (szabadság, betegség óradíja) magától számolja az előző 6 havi lapból. A jobb oldali dobozban havonta felülírható (sárga): távolléti díj, besorolási bér (pl. béremelés előtt), kereten felüli túlóra órái, egyéb bruttó és levonás.', False),
    ('', False),
    ('Kódok:', True),
    ('N  – nappalos műszak 06:00–18:00 (12 óra: 4 óra délutáni pótlék, 12 óra folytonos pótlék)', False),
    ('É  – éjszakás műszak 18:00–06:00 (12 óra: 4 óra délutáni, 8 óra éjszakai, 12 óra folytonos pótlék)', False),
    ('O  – pihenőnap', False),
    ('SZ – fizetett szabadság (12 óra × távolléti díj)', False),
    ('B  – betegszabadság (12 óra × távolléti díj × 70%) – a táppénzt (16. naptól) nem számolja', False),
    ('TN – túlóra pihenőnapon, nappal (12 óra alapbér + 100% pótlék + műszakpótlékok)', False),
    ('TÉ – túlóra pihenőnapon, éjszaka (12 óra alapbér + 100% pótlék + műszakpótlékok)', False),
    ('', False),
    ('Számítás (valódi bérlapokból visszafejtve és forintra ellenőrizve):', True),
    ('• Havibéres alapbér = besorolási bér × ledolgozott óra / ledolgozandó óra', False),
    ('• Pótlékok: (besorolási bér / 174) × pótlék%, negyed forintra kerekítve, × a havi pótlékos órák (du. 26%, éj. 49%, folytonos 12%)', False),
    ('• Túlóra alapbér órabére = besorolási bér / a hónap ledolgozandó órái; pótléka a /174-es órabérből', False),
    ('• Önkéntes nyugdíjpénztári munkáltatói hozzájárulás: a bér 5%-a bruttóban, nettó része levonásként a pénztárba megy', False),
    ('• TB-járulék 18,5%, SZJA 15% a családi kedvezménnyel csökkentett alapból; ami a kedvezményből megmarad, a járulékot csökkenti', False),
    ('• Ünnepnapi munka: 100% pótlék a ünnepnapra eső órákra (éjszakás műszaknál 6-6 óra a két naptári napra)', False),
    ('• Teljesítménybér, kereten felüli túlóra, szabadságpénz, hiányzásmentes jutalom: a Beállítások kifizetési naptára szerint; nem rendszeres jövedelemként adózik', False),
    ('', False),
    ('A távolléti díj automatikus: besorolási bér ÷ a hónap ledolgozandó órái + az előző 6 hónap délutáni, éjszakai és folytonos pótléka ÷ az alatt ledolgozott napok beosztás szerinti órái (2026-os bérlapokkal forintra ellenőrizve). Január–júniusnál az előző év helyett ugyanennek az évnek a második félévét veszi (a beosztás ismétlődik); ha a bérlapodon más szerepel, írd a havi lap sárga cellájába.', False),
    ('(Fizetett szabadság összege / órái). A családi kedvezményt a gyerekszámból számolja; ha nálad más (pl. megosztott), írd be az egyéni összeget.', False),
    ('Nem számolja: táppénz, keret végi elszámolás, SZÉP-kártya (az nem része az utalásnak), egyéb prémium (ezt az „Egyéb bruttó” cellába írhatod).', False),
]
for i, (t, b) in enumerate(guide, 1):
    u.cell(i, 1, t).font = font(bold=b, size=14 if i == 1 else 10)
u.column_dimensions['A'].width = 130

# ---------- Beállítások ----------
s = wb.create_sheet('Beállítások')
s['A1'] = 'Beállítások'; s['A1'].font = font(bold=True, size=14)
params = [
    ('Ev', 'ÉV', EV, '0', 'Erre az évre számol minden havi lap'),
    ('Nev', 'Név', None, None, 'Szabadon írható'),
    ('Muszak', 'Műszak (A / B / C / D)', 'D', None, 'A beosztás ebből a műszakból jön'),
    ('Alapber', 'Besorolási bér (Ft/hó)', 500000, FT, 'Bérlap: Besorolási bér/Havi'),
    ('TavDij', 'Távolléti díj óradíja – kézi (Ft/óra)', None, '#,##0.00" Ft"', 'Hagyd ÜRESEN: havonta automatikusan számolja (besorolási bér / a hónap ledolgozandó órái + az előző 6 havi lap délutáni+éjszakai+folytonos pótléka / az alatt ledolgozott órák). Csak fix értékhez töltsd ki'),
    ('Gyerek', 'Gyermekek száma (kedvezményezett eltartott)', 0, '0', '0 = nincs családi kedvezmény. 2026–2027: 1 gyerek 133 330, 2 gyerek 266 660/fő, 3+ gyerek 440 000/fő adóalap-csökkentés'),
    ('KedvEgyeni', 'Családi kedvezmény egyéni összege (Ft/hó)', None, FT, 'Csak ha eltér (pl. megosztod a házastárssal): a bérlap „Érvényesített családi adókedvezmény” sora. Üresen: a gyerekszámból számol'),
    ('CsaladiKedv', 'Családi kedvezmény, amivel számol (Ft/hó)', '=IF(N(KedvEgyeni)>0,KedvEgyeni,N(Gyerek)*CHOOSE(MIN(N(Gyerek),3)+1,0,133330,266660,440000))', FT, 'Számolt érték'),
    ('NYPszaz', 'Önk. nyugdíjpénztár munkáltatói %', 0.05, '0.0%', '0% ha nem vagy pénztártag'),
    ('DuPct', 'Délutáni műszakpótlék', 0.26, '0%', ''),
    ('EjPct', 'Éjszakai műszakpótlék', 0.49, '0%', ''),
    ('FolyPct', 'Folytonos műszakpótlék', 0.12, '0%', ''),
    ('TulPihPct', 'Túlóra pótlék pihenőnapon', 1.0, '0%', ''),
    ('TulPct', 'Túlóra pótlék munkanapon (+órák)', 0.5, '0%', 'Feltételezés (Mt. 143. §)'),
    ('UnnepPct', 'Ünnepnapi pótlék', 1.0, '0%', 'Feltételezés (Mt. 140. §)'),
    ('BetegPct', 'Betegszabadság a távolléti díjból', 0.7, '0%', ''),
    ('TBPct', 'TB-járulék', 0.185, '0.0%', ''),
    ('SZJAPct', 'SZJA', 0.15, '0%', ''),
    ('Oszto', 'Pótlék órabér osztó', 174, '0', 'Besorolási bér / 174'),
    ('SzabPenzPct', 'Szabadságpénz (12 havi alapbér %-a)', 0.0325, '0.00%', 'Évente egyszer; 2026-ban június 9-én fizették (májusi bérlap)'),
    ('HMJ', 'Hiányzásmentes jutalom (Ft)', 150000, FT, '2026-ban 150 000 Ft, február 9-én (januári bérlap). 0, ha nem jár'),
    ('SzabEves', 'Éves szabadság (óra)', None, '0.##', 'Bérlap: „Évi szabadság … nap / … óra”. 12 órás szabadnap = 1,5 nap (8 óra = 1 nap)'),
    ('SzabElozo', 'Már kivett, a naptárba nem írt szabadság (óra)', None, '0.##', 'Ha év közben kezded: az addig kivett órák'),
    ('KeretSzorzo', 'Kereten felüli túlóra óradíja (× pótlék-órabér)', 1.5, '0%', 'FELTÉTELEZÉS: alapbér + 50% pótlék. Ellenőrizni kell egy márc./jún./szept. bérlappal!'),
]
s['A3'], s['B3'], s['C3'] = 'Megnevezés', 'Érték', 'Megjegyzés'
for c in 'ABC': s[c + '3'].font = font(bold=True, color='FFFFFF'); s[c + '3'].fill = HEAD
for i, (name, label, val, fmt, note) in enumerate(params, 4):
    s.cell(i, 1, label).font = font()
    c = s.cell(i, 2, val); c.border = BOX
    if isinstance(val, str) and val.startswith('='): c.font = font(bold=True); c.fill = GREY
    else: c.font = font(color='0000FF'); c.fill = YEL
    if fmt: c.number_format = fmt
    s.cell(i, 3, note).font = font(italic=True, color='666666', size=9)
    wb.defined_names[name] = DefinedName(name, attr_text=f"'Beállítások'!$B${i}")
dvs = DataValidation(type='list', formula1='"A,B,C,D"'); s.add_data_validation(dvs); dvs.add('B6')

def easter(y):
    a=y%19; b=y//100; c=y%100; d=b//4; e=b%4; f=(b+8)//25; g=(b-f+1)//3; h=(19*a+b-d-g+15)%30; i=c//4; k=c%4
    l=(32+2*e+2*i-h-k)%7; m=(a+11*h+22*l)//451; mo=(h+l-7*m+114)//31; da=((h+l-7*m+114)%31)+1
    return dt.date(y, mo, da)
hols = []
for y in range(2024, 2052):
    E = easter(y)
    hols += [dt.date(y,1,1), dt.date(y,3,15), dt.date(y,5,1), dt.date(y,8,20), dt.date(y,10,23), dt.date(y,11,1), dt.date(y,12,25), dt.date(y,12,26)]
    if y >= 2026: hols.append(dt.date(y,12,24))  # 2026. évi LXXII. törvény
    hols += [E + dt.timedelta(o) for o in (-2, 0, 1, 49, 50)]
hols.sort()
hs = wb.create_sheet('Ünnepnapok')
hs['A1'] = 'Ünnepnapok (2024–2051, húsvét és pünkösd számítva; dec. 24. 2026-tól)'; hs['A1'].font = font(bold=True)
for i, d in enumerate(hols, 3):
    c = hs.cell(i, 1, d); c.number_format = 'yyyy.mm.dd.'
hs.column_dimensions['A'].width = 16
wb.defined_names['Unnepnapok'] = DefinedName('Unnepnapok', attr_text=f"'Ünnepnapok'!$A$3:$A${2+len(hols)}")
s['G2'] = 'Kifizetési naptár (a BÉRLAP hónapja szerint – az utalás a következő hónap 9-e körül jön)'; s['G2'].font = font(bold=True)
hd = ['Bérlap hónapja', 'Utalás', 'Teljesítménybér % (bérből)', 'Kereten felüli túlóra (1 = igen)', 'Szabadságpénz (1 = igen)', 'Hiányzásmentes jutalom (1 = igen)']
for j, h in enumerate(hd, 7):
    c = s.cell(3, j, h); c.font = font(bold=True, color='FFFFFF', size=9); c.fill = HEAD
    c.alignment = Alignment(wrap_text=True, horizontal='center', vertical='center')
s.row_dimensions[3].height = 42
for m in range(1, 13):
    r = 3 + m
    s.cell(r, 7, MONTHS[m-1]).font = font()
    s.cell(r, 8, f'{MONTHS[m % 12]} 9.' if m < 12 else 'Január 9. (köv. év)').font = font(size=9, color='666666')
    vals = [0.12 if m in (2, 4, 7, 10) else None, 1 if m in (3, 6, 9, 12) else None,
            1 if m == 5 else None, 1 if m == 1 else None]
    for j, v in enumerate(vals, 9):
        c = s.cell(r, j, v); c.fill = YEL; c.font = font(color='0000FF'); c.border = BOX
        c.alignment = Alignment(horizontal='center'); c.number_format = '0%' if j == 9 else '0'
s['G17'] = 'A 2026. évi kifizetési rend alapján (teljesítménybér: márc./máj./aug./nov. 9.; kereten felüli túlóra: jan./ápr./júl./okt. 9.;'
s['G18'] = 'szabadságpénz: jún. 9.; hiányzásmentes jutalom: febr. 9.). Teljesítménybér: a besorolási bér %-a. Ha változik, itt írd át.'
for c in ('G17', 'G18'): s[c].font = font(italic=True, size=9, color='666666')
for nm, col in (('JutalomPct', 'I'), ('KeretFiz', 'J'), ('SzabPenzFiz', 'K'), ('HMJFiz', 'L')):
    wb.defined_names[nm] = DefinedName(nm, attr_text=f"'Beállítások'!${col}$4:${col}$15")
for L, w in zip('GHIJKL', (14, 16, 13, 13, 13, 13)): s.column_dimensions[L].width = w
s.column_dimensions['A'].width = 44; s.column_dimensions['B'].width = 16
s.column_dimensions['C'].width = 70

# ---------- Beosztás ----------
b = wb.create_sheet('Beosztás')
b['A1'] = 'Beosztás – 28 napos ciklus (a 2027-es hivatalos beosztásból), bármely évre'; b['A1'].font = font(bold=True, size=12)
b['A3'] = 'Ciklus kezdete'; b['B3'] = base27; b['B3'].number_format = 'yyyy.mm.dd.'
wb.defined_names['MintaAlap'] = DefinedName('MintaAlap', attr_text="'Beosztás'!$B$3")
b['A5'] = 'Műszak'; b['B5'] = '28 napos minta (N = nappal, É = éjszaka, O = pihenő)'
for c in ('A5', 'B5'): b[c].font = font(bold=True, color='FFFFFF'); b[c].fill = HEAD
for i, sh in enumerate('ABCD', 6):
    b.cell(i, 1, sh).font = font(bold=True)
    c = b.cell(i, 2, pat[sh]); c.font = Font(name='Consolas', size=12, color='0000FF'); c.fill = YEL
wb.defined_names['Minta28'] = DefinedName('Minta28', attr_text="'Beosztás'!$B$6:$B$9")
b['A11'] = 'Ha a cég új, eltérő beosztást ad ki, a mintát itt átírhatod (pontosan 28 betű, a ciklus kezdőnapjától).'; b['A11'].font = font(italic=True, size=9)
top = 13
b.cell(top, 1, '2027 – keret-eltérés (óra), a 2027-es PDF utolsó oszlopa; más évben 0 (a havi lapon beírható)').font = font(bold=True)
b.cell(top + 1, 1, 'Hónap').font = font(bold=True)
for j, sh in enumerate('ABCD', 2):
    c = b.cell(top + 1, j, sh); c.font = font(bold=True, color='FFFFFF'); c.fill = HEAD; c.alignment = Alignment(horizontal='center')
for m in range(1, 13):
    b.cell(top + 1 + m, 1, MONTHS[m-1])
    for j, sh in enumerate('ABCD', 2): b.cell(top + 1 + m, j, diffs[(sh, m, 2027)]).alignment = Alignment(horizontal='center')
wb.defined_names['Keret2027'] = DefinedName('Keret2027', attr_text=f"'Beosztás'!$B${top+2}:$E${top+13}")
b.column_dimensions['A'].width = 16; b.column_dimensions['B'].width = 60

COLS = ['Dátum', 'Nap', 'Ünnep', 'Beosztás', 'Módosítás', 'Tényleges', 'Óra, ha nem 12', 'Ledolg.-andó óra',
        'Fizetett műszak óra', 'Ledolg. munkaóra', 'Szabadság óra', 'Beteg óra', 'Túlóra pihenőnap óra', 'Túlóra +óra',
        'Du. óra', 'Éj. óra', 'Folyt. óra', 'Ünnepi óra']
WID = [12, 5, 6, 9, 10, 9, 9, 9, 9, 9, 9, 8, 10, 9, 7, 7, 8, 8]

def month_sheet(title, year, month, fixed=None, jut=None):
    JUT = jut if jut is not None else f'=ROUND(Alapber*N(INDEX(JutalomPct,{month})),0)'
    if fixed:
        KO, SZP, HM = '=0', '=0', '=0'
    else:
        col = 'FIND(Muszak,"ABCD")'
        ksum = '+'.join(f'INDEX(Keret2027,{mm},{col})' for mm in range(max(1, month - 2), month + 1))
        KO = f'=IF(N(INDEX(KeretFiz,{month}))=1,MAX(0,IF(Ev=2027,{ksum},0)),0)'
        SZP = f'=IF(N(INDEX(SzabPenzFiz,{month}))=1,ROUND(Alapber*12*SzabPenzPct,0),0)'
        HM = f'=IF(N(INDEX(HMJFiz,{month}))=1,N(HMJ),0)'
    ws = wb.create_sheet(title)
    nd = calendar.monthrange(year, month)[1] if fixed else 31
    ws['A1'] = f'{year}. {MONTHS[month-1].lower()} – bérkalkuláció' if fixed else f'=Ev&". {MONTHS[month-1].lower()} – bérkalkuláció"'; ws['A1'].font = font(bold=True, size=14)
    ws['A2'] = '="Név: "&Nev&"   |   Műszak: "&Muszak' if not fixed else '="Név: "&Nev&"   |   Minta: valódi bérlappal ellenőrzött hónap"'
    ws['A2'].font = font(size=10)
    for j, (h, w) in enumerate(zip(COLS, WID), 1):
        c = ws.cell(4, j, h); c.font = font(bold=True, color='FFFFFF', size=9); c.fill = HEAD
        c.alignment = Alignment(wrap_text=True, horizontal='center', vertical='center')
        ws.column_dimensions[c.column_letter].width = w
    ws.row_dimensions[4].height = 40
    first = 5; last = first + nd - 1
    for k in range(nd):
        r = first + k
        if fixed: ws.cell(r, 1, dt.date(year, month, k + 1))
        else: ws.cell(r, 1, f'=IF({k+1}<=DAY(EOMONTH(DATE(Ev,{month},1),0)),DATE(Ev,{month},{k+1}),"")')
        ws.cell(r, 1).number_format = 'yyyy.mm.dd.'
        ws.cell(r, 2, f'=IF(A{r}="","",CHOOSE(WEEKDAY(A{r},2),"H","K","Sze","Cs","P","Szo","V"))')
        ws.cell(r, 3, f'=IF(A{r}="","",IF(COUNTIF(Unnepnapok,A{r})>0,"Ü",""))')
        if fixed:
            ws.cell(r, 4, fixed[0].get(k + 1, 'O'))
        else:
            ws.cell(r, 4, f'=IF(A{r}="","",MID(INDEX(Minta28,FIND(Muszak,"ABCD")),MOD(A{r}-MintaAlap,28)+1,1))')
        e = ws.cell(r, 5, fixed[1].get(k + 1) if fixed else None); e.fill = YEL; e.font = font(color='0000FF', bold=True)
        ws.cell(r, 6, f'=IF(A{r}="","",IF(E{r}<>"",E{r},D{r}))')
        g = ws.cell(r, 7); g.fill = YEL; g.font = font(color='0000FF', bold=True); g.number_format = '0.##'
        isN = f'OR(F{r}="N",F{r}="TN")'; isE = f'OR(F{r}="É",F{r}="TÉ")'
        hol0 = f'(COUNTIF(Unnepnapok,A{r})>0)'; hol1 = f'(COUNTIF(Unnepnapok,A{r}+1)>0)'
        hasd = f'ISNUMBER(FIND("-",G{r}))'
        t1 = f'TIMEVALUE(TRIM(LEFT(G{r},FIND("-",G{r})-1)))*24'
        t2 = f'TIMEVALUE(TRIM(MID(G{r},FIND("-",G{r})+1,20)))*24'
        ws.cell(r, 19, f'=IF(OR({isN},{isE}),IF({hasd},ROUND(MOD({t1}-IF({isE},18,6),24),4),0),0)')
        ws.cell(r, 20, f'=IF(OR({isN},{isE}),IF(G{r}="",12,IF({hasd},ROUND(S{r}+MOD({t2}-{t1},24),4),ROUND(IF(G{r}<1,G{r}*24,G{r}),4))),0)')
        ov = lambda lo, hi: f'MAX(0,MIN(T{r},{hi})-MAX(S{r},{lo}))'
        ws.cell(r, 8, f'=IF(OR(D{r}="N",D{r}="É"),12,0)')
        ws.cell(r, 9, f'=IF(OR(F{r}="N",F{r}="É"),12,0)')
        ws.cell(r, 10, f'=IF(OR(F{r}="N",F{r}="É"),T{r}-S{r},0)')
        ws.cell(r, 11, f'=IF(F{r}="SZ",12,0)')
        ws.cell(r, 12, f'=IF(F{r}="B",12,0)')
        ws.cell(r, 13, f'=IF(OR(F{r}="TN",F{r}="TÉ"),T{r}-S{r},0)')
        n = ws.cell(r, 14); n.fill = YEL; n.font = font(color='0000FF')
        ws.cell(r, 15, f'=IF({isN},{ov(8,12)},IF({isE},{ov(0,4)},0))')
        ws.cell(r, 16, f'=IF({isE},{ov(4,12)},0)')
        ws.cell(r, 17, f'=J{r}+M{r}')
        ws.cell(r, 18, f'=IF({isN},(T{r}-S{r})*{hol0},IF({isE},{ov(0,6)}*{hol0}+{ov(6,12)}*{hol1},0))')
        for j in (19, 20):
            c = ws.cell(r, j); c.font = font(size=8, color='999999'); c.number_format = '0.##'
        for j in range(1, 19):
            c = ws.cell(r, j); c.border = BOX
            if j not in (5, 7, 14): c.font = font(size=10)
            if j >= 2: c.alignment = Alignment(horizontal='center')
            if 8 <= j <= 18: c.number_format = '0.##;-0.##;""'

    tr = last + 1
    ws.cell(tr, 1, 'Összesen').font = font(bold=True)
    for j in range(8, 19):
        L = ws.cell(4, j).column_letter
        c = ws.cell(tr, j, f'=SUM({L}{first}:{L}{last})'); c.font = font(bold=True)
        c.number_format = '0.##'; c.fill = GREY; c.border = BOX
    ws.column_dimensions['U'].width = 2
    for L in 'ST': ws.column_dimensions[L].hidden = True
    dv = DataValidation(type='list', formula1='"N,É,O,SZ,B,TN,TÉ"', allow_blank=True)
    ws.add_data_validation(dv); dv.add(f'E{first}:E{last}')
    rng = f'D{first}:F{last}'
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'D{first}="É"'], font=Font(color='C00000', bold=True)))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'D{first}="N"'], font=Font(color='0050B0', bold=True)))
    ws.conditional_formatting.add(f'A{first}:B{last}', FormulaRule(formula=[f'AND($A{first}<>"",WEEKDAY($A{first},2)>5)'], fill=WEEKEND))
    ws.conditional_formatting.add(f'A{first}:R{last}', FormulaRule(formula=[f'$C{first}="Ü"'], fill=PatternFill('solid', fgColor='FCE4D6')))

    T = lambda c: f'{c}{tr}'
    spec = [
        ('h', 'Óra- és díjadatok', None, 'h'),
        ('ledolg', 'Ledolgozandó óra', f'={T("H")}', '0'),
        ('ledolgott', 'Ledolgozott óra (+túlóra)', f'={T("J")}+{T("N")}', '0.##'),
        ('alapin', 'Besorolási bér ebben a hónapban, ha eltér', None, 'in'),
        ('ab', 'Besorolási bér (számoláshoz)', '=IF({alapin}<>"",{alapin},Alapber)', FT),
        ('oraber', 'Órabér (havi bér / ledolgozandó)', '=IF({ledolg}>0,ROUND(Alapber/{ledolg},0),0)', FT),
        ('pora', 'Pótlék-órabér (havi bér / 174)', '=ROUND(Alapber/Oszto,0)', FT),
        ('koin', 'Kereten felüli túlóra órái, ha eltér', None, 'inh'),
        ('kocalc', 'Kereten felüli túlóra (beosztásból, óra)', KO, '0'),
        ('keretora', 'Kereten felüli túlóra (számoláshoz, óra)', '=IF({koin}<>"",{koin},{kocalc})', '0.##'),
        ('tdin', 'Távolléti díj – ehavi, ha ismert (Ft/óra)', None, 'in2'),
        ('tdauto', 'Távolléti díj – automatikus (Ft/óra)', 'TDAUTO', '#,##0.00" Ft"'),
        ('td', 'Távolléti díj (számoláshoz)', '=IF({tdin}<>"",{tdin},IF(N(TavDij)>0,TavDij,{tdauto}))', '#,##0.00" Ft"'),
        ('szm', 'Éves szabadságból még vehető ki (óra)', '=SzabMaradt', '0.##'),
        ('szn', 'Éves szabadságból még vehető ki (nap, 8 óra = 1 nap)', '=SzabMaradt/8', '0.##'),
        ('h', 'Járandóságok', None, 'h'),
        ('alap', 'Havibéres alapbér', '=IF({ledolg}>0,ROUND(Alapber*' + T('I') + '/{ledolg},0),0)', FT),
        ('szab', 'Fizetett szabadság', f'=ROUND({T("K")}*{{td}},0)', FT),
        ('beteg', 'Betegszabadság (70%)', f'=ROUND({T("L")}*{{td}}*BetegPct,0)', FT),
        ('rendk', 'Rendkívüli munkavégzés alapbér', f'=ROUND(({T("M")}+{T("N")})*{{oraber}},0)', FT),
        ('tulpih', 'Túlóra pótlék pihenőnapon (100%)', f'=ROUND({T("M")}*{{pora}}*TulPihPct,0)', FT),
        ('tul50', 'Túlóra pótlék munkanapon (50%)', f'=ROUND({T("N")}*{{pora}}*TulPct,0)', FT),
        ('du', 'Délutáni műszakpótlék', f'=ROUND(ROUND({T("O")},2)*MROUND({{pora}}*DuPct,0.25),0)', FT),
        ('ej', 'Éjszakai műszakpótlék', f'=ROUND(ROUND({T("P")},2)*MROUND({{pora}}*EjPct,0.25),0)', FT),
        ('foly', 'Folytonos műszakpótlék', f'=ROUND(ROUND({T("Q")},2)*MROUND({{pora}}*FolyPct,0.25),0)', FT),
        ('unnep', 'Fizetett ünnep óra 100%', f'=ROUND(ROUND({T("R")},2)*MROUND({{pora}}*UnnepPct,0.25),0)', FT),
        ('nyp', 'Önk. nyugdíjpénztár munkáltatói', '=ROUND(Alapber*NYPszaz,0)', FT),
        ('jut', 'Negyedéves teljesítménybér', JUT, FT),
        ('keret', 'Kereten felüli túlóra', '=ROUND({keretora}*{pora}*KeretSzorzo,0)', FT),
        ('szabpenz', 'Szabadságpénz', SZP, FT),
        ('hmj', 'Hiányzásmentes jutalom', HM, FT),
        ('egyb', 'Egyéb bruttó (prémium…)', None, 'in'),
        ('brutto', 'Bruttó összesen', '=SUM({alap}:{egyb})', 'b'),
        ('h', 'Levonások', None, 'h'),
        ('tbr', 'TB-járulék 18,5% (rendszeres)', '=ROUND(({brutto}-SUM({jut}:{egyb}))*TBPct,0)', FT),
        ('tbnr', 'TB-járulék 18,5% (nem rendszeres)', '=ROUND(SUM({jut}:{egyb})*TBPct,0)', FT),
        ('kedv', 'Érvényesített családi kedvezmény', '=MIN(N(CsaladiKedv),{brutto})', FT),
        ('adoalap', 'Tényleges adóalap', '={brutto}-{kedv}', FT),
        ('szja', 'SZJA előleg 15%', '=ROUND(MAX(0,{brutto}-{nyp}-SUM({jut}:{egyb})-N(CsaladiKedv))*SZJAPct,0)+ROUND(MAX(0,{nyp}+SUM({jut}:{egyb})-MAX(0,N(CsaladiKedv)-({brutto}-{nyp}-SUM({jut}:{egyb}))))*SZJAPct,0)', FT),
        ('jk', 'Családi járulékkedvezmény', '=MIN({tbr}+{tbnr},ROUND((N(CsaladiKedv)-{kedv})*SZJAPct,0))', FT),
        ('nypnet', 'Önk. nyugdíjpénztár nettó (levonás)', '=ROUND({nyp}*(1-TBPct-SZJAPct),0)', FT),
        ('egyl', 'Egyéb levonás (tagdíj, letiltás…)', None, 'in'),
        ('levon', 'Levonások összesen', '={tbr}+{tbnr}-{jk}+{szja}+{nypnet}+{egyl}', 'b'),
        ('x', '', None, None),
        ('utalas', 'VÁRHATÓ UTALÁS', '={brutto}-{levon}', 'big'),
        ('x', '', None, None),
        ('h', 'A távolléti díjhoz (más hónapok használják)', None, 'h'),
        ('pot3', 'Délutáni + éjszakai + folytonos pótlék', '={du}+{ej}+{foly}', FT),
        ('mh', 'Ledolgozott napok beosztás szerinti órái (12 ó/nap)', f'={T("I")}', '0.##'),
    ]
    rowof = {k: f'$W${i}' for i, (k, *_ ) in enumerate(spec, 5)}
    rowof_plain = {k: f'W{i}' for i, (k, *_ ) in enumerate(spec, 5)}
    pidx = {k: i for i, (k, *_ ) in enumerate(spec, 5)}
    prevs = [f"'{((month - 1 - k) % 12) + 1:02d} {MONTHS[(month - 1 - k) % 12]}'" for k in range(1, 7)]
    spec = [(k, l, ('=IF({ledolg}>0,Alapber/{ledolg},Alapber/Oszto)+IFERROR((' + '+'.join(f'{p}!$W${pidx["pot3"]}' for p in prevs) + ')/(' + '+'.join(f'{p}!$W${pidx["mh"]}' for p in prevs) + '),0)') if f == 'TDAUTO' else f, fm) for k, l, f, fm in spec]
    for i, (key, lab, f, fmt) in enumerate(spec, 5):
        if f and key != 'ab': f = f.replace('Alapber', '{ab}')
        if f: f = f.format(**rowof_plain)
        a = ws.cell(i, 22, lab); v = ws.cell(i, 23, f)
        a.font = font(size=10); v.font = font(size=10)
        if fmt == 'h':
            a.font = font(bold=True, color='FFFFFF'); a.fill = HEAD; ws.cell(i, 23).fill = HEAD
        elif fmt in ('in', 'in2', 'inh'):
            v.fill = YEL; v.font = font(color='0000FF'); a.border = BOX; v.border = BOX
            v.number_format = {'in': FT, 'in2': '#,##0.00" Ft"', 'inh': '0.##'}[fmt]
        elif fmt == 'b':
            a.font = font(bold=True); v.font = font(bold=True); v.number_format = FT; v.fill = GREY; a.fill = GREY
        elif fmt == 'big':
            a.font = font(bold=True, size=14); v.font = font(bold=True, size=14, color='006100')
            v.number_format = FT; a.fill = PatternFill('solid', fgColor='C6EFCE'); v.fill = PatternFill('solid', fgColor='C6EFCE')
        elif fmt:
            v.number_format = fmt; a.border = BOX; v.border = BOX
    ws._rowof = rowof_plain
    ws.column_dimensions['U'].width = 2; ws.column_dimensions['V'].width = 36; ws.column_dimensions['W'].width = 16
    ws.freeze_panes = 'B5'
    ws.sheet_view.zoomScale = 90
    return ws

for m in range(1, 13):
    month_sheet(f'{m:02d} {MONTHS[m-1]}', EV, m)

# ---------- minták ----------
def minta(title, y, m, sch, mod, td, target, jut=None):
    w = month_sheet(title, y, m, fixed=(sch, mod), jut=jut)
    R = w._rowof
    w[R['tdin']] = td
    w['Y5'] = 'Bérlap szerint'; w['Y5'].font = font(bold=True)
    ur = int(R['utalas'][1:])
    w.cell(ur, 25, target).number_format = FT; w.cell(ur, 25).font = font(bold=True)
    w.cell(ur + 1, 25, f'=IF({R["utalas"]}=Y{ur},"✔ egyezik a bérlappal","eltérés: "&TEXT({R["utalas"]}-Y{ur},"0"))').font = font(bold=True, color='006100')
    w.column_dimensions['Y'].width = 22
    return w

# ---------- éves összesítő ----------
R = wb['01 Január']._rowof
e = wb.create_sheet('Éves összesítő', 1)
e['A1'] = '=Ev&" – éves összesítő"'; e['A1'].font = font(bold=True, size=14)
hdr = ['Hónap', 'Ledolgozandó óra', 'Ledolgozott óra', 'Szabadság óra', 'Bruttó', 'TB-járulék', 'SZJA', 'Levonások összesen', 'Várható utalás']
for j, h in enumerate(hdr, 1):
    c = e.cell(3, j, h); c.font = font(bold=True, color='FFFFFF'); c.fill = HEAD
    c.alignment = Alignment(wrap_text=True, horizontal='center')
    e.column_dimensions[c.column_letter].width = 16 if j > 1 else 14
e.row_dimensions[3].height = 32
for m in range(1, 13):
    r = 3 + m; sn = f"'{m:02d} {MONTHS[m-1]}'"; tr = 36
    vals = [MONTHS[m-1], f'={sn}!{R["ledolg"]}', f'={sn}!{R["ledolgott"]}', f'={sn}!K{tr}', f'={sn}!{R["brutto"]}',
            f'={sn}!{R["tbr"]}+{sn}!{R["tbnr"]}-{sn}!{R["jk"]}', f'={sn}!{R["szja"]}', f'={sn}!{R["levon"]}', f'={sn}!{R["utalas"]}']
    for j, v in enumerate(vals, 1):
        c = e.cell(r, j, v); c.border = BOX
        c.font = font(color='008000' if j > 1 else '000000', bold=(j == 9))
        c.number_format = '0.##' if j <= 4 else FT
e.cell(16, 1, 'Összesen').font = font(bold=True)
for j in range(2, 10):
    L = e.cell(3, j).column_letter
    c = e.cell(16, j, f'=SUM({L}4:{L}15)'); c.font = font(bold=True); c.fill = GREY
    c.number_format = '0.##' if j <= 4 else FT
e['A19'] = 'Szabadság'; e['A19'].font = font(bold=True, size=12)
sz = [('Éves keret', '=N(SzabEves)'), ('Korábban kivett (nem a naptárban)', '=N(SzabElozo)'), ('Naptárba írt szabadság', '=D16'),
      ('Felhasználva összesen', '=B21+B22'), ('Még kivehető', '=B20-B23')]
e.cell(19, 2, 'Óra').font = font(bold=True); e.cell(19, 3, 'Nap (8 óra = 1 nap)').font = font(bold=True)
for i, (l, f) in enumerate(sz, 20):
    e.cell(i, 1, l).font = font(bold=(i == 24))
    c = e.cell(i, 2, f); c.number_format = '0.##'; c.border = BOX; c.font = font(bold=(i == 24))
    c = e.cell(i, 3, f'=B{i}/8'); c.number_format = '0.##'; c.border = BOX; c.font = font(bold=(i == 24))
for c in ('B24', 'C24'): e[c].fill = PatternFill('solid', fgColor='C6EFCE')
wb.defined_names['SzabMaradt'] = DefinedName('SzabMaradt', attr_text="'Éves összesítő'!$B$24")

wb.move_sheet('Ünnepnapok', offset=len(wb.sheetnames) - 1 - wb.sheetnames.index('Ünnepnapok'))
wb.save(OUT)
print('ok')
