# Fejlesztői források

Az alkalmazás és az Excel ebből a mappából épül. A kész fájlokat (`app/src/main/assets/index.html`, `excel/Berkalkulator.xlsx`) ezekből kell újragenerálni, kézzel ne szerkeszd őket.

| Fájl | Mi ez |
|---|---|
| `calc.js` | Számolómotor (bérlap-tételek, járulékok, SZJA, családi kedvezmény, távolléti díj). Az app és a teszt is ezt használja. |
| `src.html` | Az alkalmazás felülete (HTML+CSS+JS). A `/*CALC*/` helyére a `calc.js`, a `/*DATA*/` helyére a `data3.json` kerül. |
| `data3.json` | Beosztás: A/B/C/D 28 napos minta (2027-01-01-től), 2027-es keret-eltérések. |
| `beosztas-2027.txt` | A 2027-es hivatalos éves beosztás szövegként – ebből készül az Excel. |
| `build_app.py` | Összerakja az `index.html`-t az Android/Windows/Linux apphoz. |
| `build_excel.py` | Elkészíti az `excel/Berkalkulator.xlsx`-et (openpyxl). Év: `EV=2027`. |
| `test.js` | Regressziós teszt kitalált adatokkal: `node src/test.js`. |

## Munkamenet

```sh
# módosítás után
node src/test.js              # minden sor OK?
python3 src/build_app.py      # app/src/main/assets/index.html
python3 src/build_excel.py    # excel/Berkalkulator.xlsx (utána LibreOffice-szal újraszámolható)
git commit -am "…" && git push   # a GitHub Actions megépíti és kiadja az új verziót
```

A verziószámot (`__APPVER__`) a GitHub Actions írja be (1.0.<futásszám>). Az Excelben és a README „Újdonságok” táblázatában kézzel kell frissíteni.

**Adatvédelem:** a tároló nyilvános – valódi bért, nevet, bérlapot ne tegyél bele. Alapértelmezett besorolási bér: 500 000 Ft. A vezető beállítók nevei csak a felhasználó saját beállításában vannak.
