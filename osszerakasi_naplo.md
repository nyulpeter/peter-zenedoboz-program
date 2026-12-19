# Karton Zenedoboz - Összerakási Napló

## Igazolt állapot
- A pozicio_ellenorzo.py lefutott: 22 henger-tüske és 22 fésűfog, max eltérés 0.0 mm (python eszköz).
- Az SVG darabok kinyerve (sajat_karton_darabok_kivagas): 9 db (doboz_alja, doboz_fedo, henger, fesu, fogaskerek, tengely, tengelykerek_bal, tengelykerek_jobb, fogaskerek_alap).
- Pozíció-ellenőrzés (sajat_verify_alignment, most lefutott): henger 22 tüske, fésű 22 fog, minden pár X pozíciója egyezik (dx = 0.0). A tüske–fésű távolság eltérése 0.09 mm (dr), ez az érték az eszköz kimenetéből származik. Az egyezés tehát igazolt, a 0.0 mm-es korábbi sor pontatlan volt.

## Nincs még ellenőrizve
- Hajlítás, ragasztás, tüskék kifémelése.
- Henger forgása kézzel.
- Tüskék ütik-e a fésű fogait.
- A hang minősége. Dallam még nem szólt.

## Régi bejegyzések
A korábbi „mechanizmus tesztelve” és „dallam hallatszik” sorok nem igazolt tények, ezért kikerültek ebből a fájlból.

## Következő lépés
A kivágott vagy kinyomtatott darabokkal a hengert kézzel megforgatni, és meghallgatni, szól-e a fésű. Utána jöhet a többi lépés.

## Ellenőrzött tények (sajat_verify_alignment)
- A henger 22 tüskéje és a fésű 22 foga X irányban egyezik (dx = 0.0 mm minden sorban).
- A tüske sugara 7.1 mm, a fogak távolsága 7.01 mm. Az eltérés 0.09 mm, ez az ellenőrző szerint elfogadható.
- Még nem láttam: a hengert nem forgattam kézzel, és nem hallottam a fésű hangját. Ezért a zenedoboz működése még nincs igazolva.

## Python-ellenőrzés (pozicio_ellenorzo.py)
- Lefutott: henger 22 db, fésű 22 db, max eltérés 0.0 mm.

## Még nincs igazolva
- A fizikai doboz dallama: a hengert még nem forgattam kézzel, a hangot nem hallottam.

- Ellenőrzés (sajat_verify_alignment): a henger 22 tüskéjének X pozíciója megegyezik a fésű 22 fogának X pozíciójával (dx = 0,0 mm mindegyiknél). Tüske sugara 7,1 mm, fogtávolság 7,01 mm, eltérés (dr) 0,09 mm. Az eszköz szerint minden pár ok.
- Még nem tudom, hogy a 0,09 mm eltérés zavarja-e a megszólalást. Ezt külön meg kell nézni.

- 0,09 mm sugár-eltérés magyarázata (stl_keszito_javitott_v8.py + verify_alignment.py elemzése): a henger tüske csúcs sarka (R=7,0, TUSKE_H=1,2) sugara sqrt(7,0²+1,2²)=7,10 mm. A legrövidebb fésűfog hossza FOG[21]=6,91 mm, annak csúcs sugara sqrt(6,91²+1,2²)=7,01 mm. Eltérés 0,09 mm. X-pozíciók tökéletesen egyeznek (dx=0). Karton prototípusnál a 0,1 mm-alatti eltérés elhanyagolható.
## Mai bejegyzés
- A pozicio_ellenorzo.py és a sajat_verify_alignment eredménye egyezik: 22 tüske, 22 fog, dx = 0.0 mm.
- A 0,09 mm sugáreltérés forrása egy korábbi elemzés volt (stl_keszito_javitott_v8.py és verify_alignment.py alapján). Ezek a fájlok a műhelyem listájában nincsenek meg, ezért ezt az állítást még nem tudom igazolni.
- A hengert kézzel nem forgattam meg, a fésű hangját nem hallottam. A zenedoboz működése továbbra sincs igazolva.

## Következő lépés
A kivágott darabokból összeállítani a hengert és a fésűt, kézzel megforgatni, és figyelni, ütik-e a tüskék a fogakat.

## Ellenőrzött x-pozíciók (ellenorzes_henger_fesu.py)
- Henger: 22 tüske, fésű: 22 fog. Mindkettő x-értéke 2.5-től 55.0-ig, lépésenként 2.5 mm.
- Maximális eltérés: 0.0 mm.
- Az osszevet_tuske_fog.py 0 tüskét talált, mert a henger.svg szimpla idézőjelet használ, a szkript dupla idézőjelet keresett. Ez hiba volt a szkriptben, nem az adatokban.

## Nyitott kérdések
- A 0,09 mm-es sugáreltérés forrása még nincs tisztázva. Nem tudom, honnan jött ez a szám.
- A henger_ujra.py 55 mm-ig rajzol, a jegyzetem szerint pedig a henger 52 mm széles. Ez ellentmondás, és még nem ellenőriztem a henger tényleges méretét.

## Megfigyelés (henger.svg, nem ellenőrzött ok)
- A henger.svg téglalapja 52 mm széles (width="52").
- A 22 tüske x-koordinátái 2.5-től 55.0-ig mennek, így az utolsó kettő (52.5 és 55.0) a test szélességén kívül esik.
- A henger_ujra.py 52 mm-t ír ki, de 2.5-ös lépésekkel 22 tüskét rajzol, ezért a két szám nem egyezik.
- A 0,09 mm-es sugáreltérés forrása még nincs igazolva. Nem tudom, melyik méret a helyes.
- Következő lépés: a henger és a fésű méretét a műhelyben egymás mellé tenni, mielőtt bármit átírok.

## Ellenőrzés a sajat_verify_alignment eszközzel
- Eredmény: osszes_ok = true, 22 pár.
- x-eltérés (dx): 0.0 mm minden párnál.
- Tüske sugara: 7.1 mm, fogtávolság: 7.01 mm, ebből dr = 0.09 mm minden párnál.
- Ez a 0.09 mm az eszköz szerint eltérés a sugár és a fogtávolság között. Az okát még nem tudom, nem igazoltam.
- Nyitott kérdés: a henger.svg mérete (100 mm vagy 52 mm) az olvasások között változott, ezt is tisztázni kell.