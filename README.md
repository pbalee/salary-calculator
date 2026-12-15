# Bérkalkulátor 2026–2027 – Android

Folyamatos 12 órás műszakrendhez: a 2026-os és 2027-es beosztásból és a besorolási bérből kiszámolja a várható havi utalást.
Teljesen offline működik, az adatok a telefonon maradnak.

## Letöltés (mindig a legfrissebb)

| Platform | Fájl | Használat |
|---|---|---|
| Android | [Berkalkulator-2027.apk](https://github.com/pbalee/salary-calculator/releases/latest/download/Berkalkulator-2027.apk) | Telefonon megnyitni, telepíteni |
| Windows | [Berkalkulator-Windows-Portable.exe](https://github.com/pbalee/salary-calculator/releases/latest/download/Berkalkulator-Windows-Portable.exe) | Telepítés nélkül, csak elindítani |
| Arch Linux | [Berkalkulator-Linux.pacman](https://github.com/pbalee/salary-calculator/releases/latest/download/Berkalkulator-Linux.pacman) | `sudo pacman -U Berkalkulator-Linux.pacman`, majd `berkalkulator` |
| Linux (bármely) | [Berkalkulator-Linux.AppImage](https://github.com/pbalee/salary-calculator/releases/latest/download/Berkalkulator-Linux.AppImage) | `chmod +x`, indítás (Archon kell a `fuse2`) |

Az asztali változat forrása a `desktop/` mappában van (Electron); a felület ugyanaz az `index.html`, mint az Androidé.

## APK készítése GitHubon (nem kell hozzá Android Studio)

1. Hozz létre egy új repót a GitHubon, és töltsd fel ennek a mappának a tartalmát
   (a rejtett `.github` mappával együtt).
2. A repóban az **Actions** fülön elindul az „APK build” (vagy indítsd el: *Run workflow*). Kb. 3–5 perc.
3. A kész futásnál alul, az **Artifacts** részben töltsd le a `Berkalkulator-2027-apk` csomagot – benne az APK.
4. Telefonon nyisd meg, engedélyezd az „ismeretlen forrásból” telepítést.

## Helyben, Android Studióval
Nyisd meg a mappát, majd *Build → Build APK(s)*.

## Frissítés
A felület egyetlen fájl: `app/src/main/assets/index.html`. Ha cseréled és feltöltöd, a GitHub újra lefordítja.
Új verziónál emeld a `versionCode` értékét az `app/build.gradle`-ben, hogy a telefon frissítésként telepítse.
