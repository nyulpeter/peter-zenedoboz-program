# Zenedoboz 1:1 - Fizikai prototípus: kész csomag a nyomtatáshoz

## Generált STL fájlok (9 db)
- doboz_alja.stl (408 háromszög)
- doboz_fedo.stl (24 háromszög)
- henger_tuskekkel.stl (864 háromszög)
- fesu.stl (132 háromszög)
- fogaskerek_teljes.stl (480 háromszög)
- tengely.stl (96 háromszög)
- tengelykerek_bal.stl (24 háromszög)
- tengelykerek_jobb.stl (24 háromszög)
- fogaskerek_alap.stl (480 háromszög)

## Nyomtatási paraméterek (PLA, 0.4 mm fúvók)
- Rétegmagasság: 0.2 mm
- Töltés: 20% (fogaknál: fogaskerek 100%)
- Sebesség: 40 mm/s (fogaknál 20 mm/s)
- Hőfok: 200/60 °C
- Támogatás: csak henger és tengely (tree support)

## Színek / anyagok javaslat
- Alap: barna PLA
- Fedő: fehér PLA
- Fésű: ezüst/szürke PLA
- Henger: arany/sárga PLA
- Tengely + tengelykerékek: szürke PLA

## Szükségesそりゃrak (nem nyomtatott)
- M3x12 csavar: 8 db (4 alap, 4 fedő)
- M3x6 rögzítő csavar: 1 db (tengelyhez)
- Tengelykerék sinking: 8x3x4 mm (2 db, ha nem nyomtatod őket)

## Összeszerelés sorrendje
1. Alap kitépítése, elemek megtisztítása (támogatás eltávolítása)
2. Tengelykerékek bepréselése az alap bal/jobb lyukaiba
3. Tengely behelyezése a kerékekbe, jobbra kifelé nyújtva
4. Henger rögzítése a tengelyen M3x6 csavarral (az egyenes szakaszon)
5. Fésű behelyezése az alapba (bal oldalt, fogak fel, z_offset pozíció)
6. Fedő rögzítése M3x12 csavarakkal (4 sarok)
7. Húzgomb ellenőrzése: szabadon forogjon, ne csapódjon

## Hangteszt dallam (a henger tüske-elrendezése alapján)
A henger 4 soros, minden sor 8 ütemben:
- Sor 1: C5 C5 E5 E5 G5 G5 C6 C6
- Sor 2: C6 C6 G5 G5 E5 E5 C5 C5
- Sor 3: C5 E5 G5 C6 G5 E5 C5 C5
- Sor 4: C5 C5 E5 E5 G5 G5 C6 C6

Várható frekvenciák:
- C5: 523.25 Hz (fog hossza 18.94 mm)
- E5: 659.25 Hz (fog hossza 16.87 mm)
- G5: 783.99 Hz (fog hossza 15.47 mm)
- C6: 1046.50 Hz (fog hossza 13.39 mm)

## Tesztelési lépések
1. Üres futtatás: 10 fordulat, csattogás figyelése
2. Lassú forgatás: dallam hallása
3. Hangmagasság ellenőrzése hangolóval/app-pal
4. Ha nem tiszta: fésűfogak csiszolása, fésű behúzása/kihúzása
5. Ha henger nem üt: henger tengelyen pozíció finomhangolása
6. Dallam 3x lejátszása, stabilitás megjegyzése

## Hibaelhárítás
- Zümmögés: tengelykerék hiányzik/kopott → újranyomtatás
- Fog törése: túl vékony (0.5 mm) → következő verzió 0.7 mm
- Henger csavarai nem érnek: comb_z_offset / henger pozíció
- Fedő rezgése: vastagabb fedő (6 mm) vagy belső tömörítés

## Következő fejlesztési ötletek
- Fogak vastagság 0.7 mm-re
- Henger csavarainak precíz elhelyezése (pin mátrix)
- Cserélhető fésű-modul (külön nyomtatott fogak)
- Reszonanciakamra a doboz mélyítésével
- Motoresített verzió: 28BYJ-48 stepper + Arduino

## Forrásfájlok a műhelyben
- zenedoboz_1v1_modell.txt (SCAD forrás)
- stl_keszito.py (STL generátor)
- zenedoboz_fizikai_epitesi_utmutato.txt
- zenedoboz_vegleges_gyartasi_jegyzet.txt
- zenedoboz_osszeallitas_es_teszt.txt
- zenedoboz_nyomtatasi_ellenorzo.md
- zenedoboz_hangteszt_dallam.txt
- ez a fájl: zenedoboz_fizikai_prototipus_osszegzes.md

---
**Státusz**: Minden digitális előkészület kész. A fizikai nyomtatás és összeszerelés a valós 3D nyomtatón és alkatrészekkel történhet meg.