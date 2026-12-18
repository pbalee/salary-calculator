# BÉR//KALK – Bérkalkulátor folyamatos, 12 órás műszakrendhez

Előre megmutatja, mennyi lesz a havi utalásod: az éves beosztásból, a besorolási béredből és a beírt
szabadságokból, túlórákból kiszámolja a bérlap szerinti tételeket és a várható nettó összeget.
Működik **Androidon**, **Windowson** és **Arch Linuxon**, internet nélkül. Van mellé egy egyszemélyes **Excel-változat** is.

> A számítás valódi bérlapokon lett ellenőrizve, és forintra egyezik velük. Ettől még becslés:
> a hivatalos összeg mindig a bérlapon szereplő.

---

## Letöltés

Mindig a legfrissebb verzió:

| Platform | Fájl |
|---|---|
| Android | [Berkalkulator-2027.apk](https://github.com/pbalee/salary-calculator/releases/latest/download/Berkalkulator-2027.apk) |
| Windows (telepítés nélkül) | [Berkalkulator-Windows-Portable.exe](https://github.com/pbalee/salary-calculator/releases/latest/download/Berkalkulator-Windows-Portable.exe) |
| Arch Linux | [Berkalkulator-Linux.pacman](https://github.com/pbalee/salary-calculator/releases/latest/download/Berkalkulator-Linux.pacman) |
| Linux, telepítés nélkül | [Berkalkulator-Linux.AppImage](https://github.com/pbalee/salary-calculator/releases/latest/download/Berkalkulator-Linux.AppImage) |
| Excel (egy személyre) | [Berkalkulator.xlsx](https://github.com/pbalee/salary-calculator/raw/main/excel/Berkalkulator.xlsx) |

Az összes verzió: [Releases](https://github.com/pbalee/salary-calculator/releases)

## Telepítés

### Android
1. Töltsd le az APK-t a telefonra, és nyisd meg.
2. Engedélyezd az „ismeretlen forrásból” való telepítést, ha a telefon kéri.

### Windows
Töltsd le az `.exe`-t, és indítsd el. Nem kell telepíteni, és rendszergazdai jog sem kell hozzá.
Ha a Windows figyelmeztet, hogy ismeretlen a kiadó: **További információ → Futtatás mindenképp**.

### Arch Linux
```bash
cd ~/Letöltések 2>/dev/null || cd ~/Downloads
rm -f Berkalkulator-Linux.pacman
curl -LO https://github.com/pbalee/salary-calculator/releases/latest/download/Berkalkulator-Linux.pacman
sudo pacman -U Berkalkulator-Linux.pacman
```
Indítás a menüből (**Iroda → Berkalkulator**), vagy terminálból: `berkalkulator`.
Eltávolítás: `sudo pacman -R berkalkulator`

AppImage-ként, telepítés nélkül: `chmod +x Berkalkulator-Linux.AppImage`, majd indítás. Archon ehhez kell a `fuse2` csomag.

---

## Első lépések

A **Beállítás** fülön:

1. **Név** – így jelenik meg a fejlécben és a PDF-en.
2. **Műszak** – A, B, C vagy D.
3. **Besorolási bér** – a bérlapon: „Besorolási bér/Havi”. (A kiinduló 500 000 Ft csak minta, írd át.)
4. **Távolléti díj óradíja** – nem kell beírni, havonta magától számolja (lásd lent). Csak akkor töltsd ki, ha egész évre fix értéket akarsz. Ettől függ a szabadság és a betegszabadság díja.
5. **Gyermekek száma** – ebből számolja a családi kedvezményt. Ha megosztod a házastárssal, vagy a bérlapodon más összeg szerepel, az egyéni összeget írd be.
6. **Szabadság** – az éves keret órában. A bérlapon: „Évi szabadság … nap / … óra”.
7. Ha szeretnéd: **Vezető beállítók** nevei és a **Megjelenés** (téma).

Ennyi elég: a **Hónap** fülön már látod a beosztást és a várható utalást.

## Használat

### Kezelőfelület
- Lent három fül: **Hónap**, **Év**, **Beállítás**. A jobb alsó sarokban a verziószám látszik.
- A jobb felső sarokban a kiválasztott személy neve és műszakja. Ha több személy van, a név melletti **‹ ›** nyilakkal válthatsz, a névre koppintva a Beállításokhoz jutsz.
- Számítógépen, széles ablakban a naptár bal oldalt, az összegek és a részletek jobb oldalt vannak; keskeny ablakban ugyanaz, mint a telefonon.

### Most dolgozó műszak
A Hónap fül tetején mindig látszik, **melyik műszak dolgozik éppen most** (nappal 06–18, éjszaka 18–06), és hogy a következő váltáskor melyik jön, hány perc múlva. Ha a te műszakod, azt is jelzi. Ez az általános beosztás szerint számol, a műszakcseréket nem ismeri.

### Naptár
A naptárban a beosztásod látszik. Ha valami másképp alakult, **koppints a napra**:

| Kód | Jelentés |
|---|---|
| **N** | nappalos műszak, 06:00–18:00 |
| **É** | éjszakás műszak, 18:00–06:00 |
| **O** | pihenőnap |
| **SZ** | fizetett szabadság |
| **B** | betegszabadság |
| **TN / TÉ** | túlóra pihenőnapon, nappal vagy éjjel |

- **Ha nem 12 órát dolgoztál:** írd be a ledolgozott időt, például `10` vagy `10:30` (ezt korábbi távozásnak veszi), vagy pontos időszakkal `06:42-18:00`. Időszaknál a délutáni és éjszakai pótlékot is pontosan bontja.
- **Túlóra a műszak előtt vagy után:** órában a „Túlóra a műszak előtt/után” mezőbe.
- **Műszakcsere:** az egyik napot állítsd **O**-ra, a másikat **N**-re vagy **É**-re.

A napra koppintva azt is látod, aznap melyik műszak dolgozik nappal és éjjel, és melyik pihen (bekapcsolva a vezető beállítók nevével).

A sárga pötty jelzi a módosított napokat, a narancs dátum az ünnepnapot.

### Összegek
Az összegek a naptár alatt vannak, és **alapból el vannak rejtve** („••• •••”), hogy a munkahelyen ne lássa más – a Beállításoknál a besorolási bér is.
A **Mutasd** gombbal jelennek meg. Kilépéskor vagy a telefon lezárásakor az app újra elrejti őket.

A **Részletek** a bérlap tételeit mutatja: alapbér, pótlékok, jutalmak, járulékok, SZJA.
Az **Ehavi egyedi adatok** résznél egy hónapra felülírhatod a távolléti díjat, a besorolási bért (például béremelés előtt), a kereten felüli túlóra óráit, és megadhatsz egyéb bruttót vagy levonást.

### Szabadság
Ha megadtad az éves keretet, a naptár felett látszik, mennyi szabadság vehető még ki, órában és napban.
Egy 12 órás szabadnap **1,5 napnak** számít (8 óra = 1 nap).

### Lapozás és évek
A hónapok között a **‹ ›** nyilakkal vagy oldalra húzással lapozhatsz, és az év határán is átlép (decemberből a következő év januárjára). A **hónap nevére koppintva** a mai hónapra ugrik. Felül a **‹ 2027 ›** nyilakkal egész évet is válthatsz (2020–2060). A beosztást minden évre a 2027-es hivatalos
beosztás 28 napos ciklusából számolja, az ünnepnapokat (húsvét és pünkösd is, és 2026-tól december 24-ét) magától tudja.
Az **Év** fül az egész év utalásait mutatja.

### Több személy, adatfájl
A **Beállítás → Személyek és adatfájl** résznél:

- **+ Új személy:** több ember adatai is vezethetők egy appban. A névre koppintva (vagy a fejlécben a ‹ › nyilakkal) váltasz közöttük.
- **Személy törlése:** a kiválasztott személyt törli (kétszer kell rákoppintani).
- **Mentés fájlba:** az összes személyt, a vezető beállítók neveit és a témát egy `.json` fájlba menti.
- **Megnyitás fájlból:** betölt egy ilyen fájlt. Utána kiválaszthatod, kiket veszel át, és hogy a beállításokat (vezető beállítók nevei, téma) is átvegye-e. Az azonos nevű személyt felismeri és felülírja, így nem lesz kétszer ugyanaz a név.

A fájl telefonról gépre és gépről telefonra is átvihető.

### Vezető beállítók
A **Beállítás → Vezető beállítók** résznél bepipálhatod, hogy a műszakok mellett a vezető beállító neve is látszódjon, és beírhatod a négy nevet. A nevek a „most dolgozik” sávban és a napra koppintva jelennek meg, és a mentésfájlba is bekerülnek.

### Nyomtatás / PDF
A **Beállítás → Nyomtatás / PDF** résznél kiválasztod a kezdő és a záró hónapot (legfeljebb 12 hónap, évhatáron át is), és a teljes időszak **egyetlen A4-es lapra** kerül a kiválasztott témában. **Bérösszeg nem kerül a PDF-be.**

- **Tájolás:** álló vagy fekvő. Fekvőben a hónapok legfeljebb 4 oszlopban, állóban 3 oszlopban vannak.
- **Mi legyen rajta** (pipákkal, megjegyzi): név és műszak a fejlécben, a vezető beállító neve, az eltérések hónaponként (pl. „SZ: 4, 5”), az összesítő mezők (ledolgozandó, ledolgozott, szabadság…), a jelmagyarázat, a „BÉR//KALK verzió · dátum” felirat, és a **háttérszín** (alapból be van kapcsolva; ha kiveszed, fehér lapra nyomtat, a téma kiemelőszíneivel). A cím (időszak) és a naptárak mindig rajta vannak; a hónapok mellett csak akkor áll évszám, ha az időszak közben új év kezdődik.

Gépen mentésablak nyílik; telefonon a nyomtatás ablakban válaszd a „Mentés PDF-ként” lehetőséget.

### Témák
A **Beállítás → Megjelenés** résznél 26 téma: Cyberpunk, Iroda, Windows 11, Windows 95, Terminál, Pasztell, GNOME Adwaita (világos és sötét), KDE Breeze Dark, Catppuccin Mocha és Latte, Nord, Dracula, Gruvbox, Arch Linux, Ubuntu Yaru, Solarized (világos és sötét), Tokyo Night, One Dark, Monokai, Rosé Pine, Everforest, Kanagawa, Synthwave és Papír (fekete-fehér).

A téma a PDF-re is vonatkozik. Nyomtatáshoz a **Papír** téma a legjobb (fekete-fehér, az éjszakák csíkozva), de a világos témák (Iroda, Adwaita, Latte, Solarized világos, Ubuntu) is takarékosak.

---

## Adatok és mentés

Minden változtatást **azonnal, magától elment** az adott eszközön. Az eszközök nem szinkronizálnak egymással:
a másik eszközre a **Mentés fájlba** / **Megnyitás fájlból** gombbal viheted át az adatokat.

| Platform | Hol vannak az adatok |
|---|---|
| Android | az app saját tárhelyén (az app törlésével elvesznek) |
| Windows | `%APPDATA%\Berkalkulator` |
| Arch Linux | `~/.config/Berkalkulator` |

A mentésfájl tartalma: az összes személy (beállítások, naptár, havi adatok), a vezető beállítók nevei és a téma.
Bérrel kapcsolatos adat van benne, ezért csak megbízható helyre másold.

### Frissítés
- **Windows:** töltsd le újra az `.exe`-t, és cseréld le vele a régit. Az adatok megmaradnak.
- **Arch Linux:** a fenti `curl` és `sudo pacman -U` parancsokkal. Az adatok megmaradnak.
- **Android:** az 1.0.31-es verziótól az app állandó, saját kulccsal van aláírva, így az új verzió **törlés nélkül, frissítésként** települ a régire, és az adatok megmaradnak.
  - **Egyszer, utoljára** (ha 1.0.31-nél régebbi van a telefonon): a régi appot még törölni kell, és ezzel a telefonon tárolt adatok is törlődnek. Ezért előtte:
    1. **Mentés fájlba** a régi appban,
    2. a régi app törlése, az új telepítése,
    3. **Megnyitás fájlból** az új appban.

---

## Excel-változat

Az [excel/Berkalkulator.xlsx](https://github.com/pbalee/salary-calculator/raw/main/excel/Berkalkulator.xlsx) ugyanazzal a számítással dolgozik, mint az alkalmazás (az „Útmutató” lapon látszik, melyik verzióval), de **egy személyre**: mindenki a saját példányát vezeti.

- A **Beállítások** lapon a sárga cellák: ÉV, műszak, besorolási bér, gyermekek száma, éves szabadság. A távolléti díjat üresen hagyhatod – magától számolja.
- Havonta egy lap (01 Január … 12 December): a beosztás magától kitöltődik, a **Módosítás** oszlopba írhatod a kódot (N, É, O, SZ, B, TN, TÉ), mellé a nem 12 órás napot és a túlórát.
- A jobb oldali dobozban a bérlap szerinti tételek és a várható utalás; az **Éves összesítő** lapon az év és a szabadság-keret.
- **Minden évhez külön fájlt** használj (Mentés másként, pl. Berkalkulator_2028.xlsx), és abban írd át az évet.

---

## Újdonságok

| Verzió | Változás |
|---|---|
| 1.0.31 | Állandó aláíró kulcs: Androidon ezután a frissítés törlés nélkül települ (az átálláskor még egyszer törölni kell a régit) |
| 1.0.30 | Távolléti díj pontosítása: az osztó a ledolgozott napok beosztás szerinti órái (2026. máj.–nov. jelenléti ívekkel ellenőrizve) |
| 1.0.29 | A mentésfájl az évet is tárolja (betöltés után ugyanazt az évet mutatja, a szabadságkerettel együtt); ha egy évre nincs megadva szabadságkeret, az előző évit viszi tovább |
| 1.0.28 | Távolléti díj automatikusan, havonta (2026-os bérlapokkal forintra ellenőrizve); a korábban beírt fix érték törlődik |
| 1.0.27 | December 24. ünnepnap (2026-tól); besorolási bér alapból rejtve a beállításokban is; PDF: háttérszín nyomtatása kapcsolható |
| 1.0.25 | Leírások és súgószövegek frissítése |
| 1.0.24 | PDF: évszám csak évváltáskor; 11 új téma (Ubuntu Yaru, Solarized, Tokyo Night, One Dark, Monokai, Rosé Pine, Everforest, Kanagawa, Synthwave, Papír) |
| 1.0.23 | PDF: választható elemek, fekvő tájolás |
| 1.0.21 | Mentésfájl: vezető beállítók és téma is; betöltéskor nincs duplikált név |
| 1.0.20 | PDF: a teljes időszak egy lapon, bérösszegek nélkül |
| 1.0.18 | Vezető beállítók nevei |
| 1.0.17 | Napra koppintva az aznapi műszakok |
| 1.0.16 | „Most dolgozik” sáv |
| 1.0.15 | Személylapozás a fejlécben, verziószám, Linux-témák |
| 1.0.14 | Hónaplapozás évhatáron át, ugrás a mai hónapra |
| 1.0.12 | Szabadság-keret, bármely év (2020–2060) |
| 1.0.11 | Több személy, adatfájl mentés/betöltés, széles asztali nézet |

---

## Hogyan számol?

Valódi bérlapokból visszafejtve:

- **Havibéres alapbér** = besorolási bér × ledolgozott óra / a hónap ledolgozandó órái
- **Műszakpótlékok:** a (besorolási bér / 174) pótlék-órabérből, a havi pótlékos órákra:
  - délutáni (14–22 óra): 26%
  - éjszakai (22–06 óra): 49%
  - folytonos: 12%
- **Túlóra pihenőnapon:** alapbér + 100% pótlék. **Túlóra a műszak előtt vagy után:** alapbér + 50%.
- **Ünnepnapi munka:** 100% pótlék az ünnepnapra eső órákra.
- **Fizetett szabadság:** óra × távolléti díj. **Betegszabadság:** a távolléti díj 70%-a.
- **Távolléti díj (Ft/óra):** besorolási bér ÷ a hónap ledolgozandó órái + pótlékátlag. A pótlékátlag: az előző 6 hónap délutáni, éjszakai és folytonos pótléka ÷ az alatt ledolgozott napok beosztás szerinti órái (12 óra/nap; a túlóra, a szabadság és a „Magán” idő nem csökkenti/növeli). Az ünnepi és a túlóra-pótlék nem számít bele. 2026. júl., aug. és nov. bérlapon forintra egyezik. Az Excelben január–júniusnál az előző év helyett ugyanennek az évnek a második félévét veszi.
- **Önkéntes nyugdíjpénztár:** a munkáltatói rész (alapból a bér 5%-a) bekerül a bruttóba, nettó része levonásként a pénztárba megy.
- **Levonások:** TB-járulék 18,5%, SZJA 15%.
  - Az SZJA a családi kedvezménnyel csökkentett alapból számolódik.
  - A családi kedvezmény gyermekenként: 1 gyerek 133 330 Ft, 2 gyerek 266 660 Ft, 3 vagy több gyerek 440 000 Ft adóalap-csökkentés.
- **Év közbeni kifizetések** (a beállításokban átírható naptár szerint):
  - negyedéves teljesítménybér: a bér 12%-a;
  - kereten felüli túlóra: negyedévente;
  - szabadságpénz: a 12 havi alapbér 3,25%-a;
  - hiányzásmentes jutalom.

**Nem számolja:** táppénz (a 16. naptól), SZÉP-kártya (nem része az utalásnak), egyéb prémiumok
(ezeket az „Egyéb bruttó” mezőbe írhatod).

A kereten felüli túlóra óradíja (az alapbér + 50%) csak becslés. A pontos szabályt egy negyedév végi bérlappal lehet ellenőrizni.

---

## Fejlesztőknek

```
app/src/main/assets/index.html   ← a teljes felület és számítás (egyetlen fájl, minden platform ezt használja)
app/…                            ← Android (WebView) – Java, Gradle
desktop/                         ← Windows / Linux (Electron, electron-builder)
.github/workflows/build.yml      ← minden push után lefordítja mindhárom platformot, és kiadást készít
```

Helyi fordítás:

```bash
# Android
gradle assembleRelease

# Asztali (Windows / Linux)
cd desktop
mkdir -p web && cp ../app/src/main/assets/index.html web/
npm install
npm start        # kipróbálás
npm run dist     # csomag a dist/ mappába
```

A felület módosításához elég az `app/src/main/assets/index.html` fájlt szerkeszteni. Push után a GitHub
Actions mindhárom platformra új kiadást készít.

## Licenc

MIT, lásd a [LICENSE](LICENSE) fájlt.
