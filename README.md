# Angol-magyar szótár Kindle-re

Kindle-re már régóta elérhető az interneten egy angol-magyar szótár, az 1.6-os verzió. Abból viszont sok kifejezés és szleng hiányzik, ezért olvasás közben gyakran nem találtam meg benne, amit kerestem.

Ezért készítettem egy bővebb változatot. A cél az, hogy **szinte minden angol szót ki lehessen szótárazni**, amivel egy könyvben találkozol: a ritkább szavakat, a kifejezéseket és a szlenget is. Ingyenes, és internet sem kell hozzá.

## [⬇ A szótár letöltése (kb. 23 MB)](https://github.com/Mrlouder/angol-magyar-kindle-szotar/releases/latest/download/Angol-magyar-szotar.mobi)

A fenti sorra kattintva letöltődik az **`Angol-magyar-szotar.mobi`** fájl. Másra nincs szükséged erről az oldalról.

## Telepítés

Számítógép és USB-kábel kell hozzá. E-mailben vagy a „Send to Kindle” oldalon **ne** küldd át, mert úgy csak könyv lesz belőle, nem szótár.

### 1. Másold fel a Kindle-re

1. Kösd a Kindle-t USB-kábellel a számítógéphez.
2. Nyisd meg a Fájlkezelőben az **Ez a gép**, majd a **Kindle** elemet. (Ha itt egy **Internal Storage** mappát látsz, lépj be abba is.)
3. Nyisd meg a **documents** mappát, azon belül a **dictionaries** mappát, és ide másold a letöltött fájlt: `documents\dictionaries`. (Ha nálad nincs **dictionaries** mappa, másold a **documents** mappába.)
4. Ha kész a másolás, válaszd le a Kindle-t.

### 2. Állítsd be szótárnak

1. A Kindle-ön nyisd meg: **Beállítások > Nyelv és szótárak > Szótárak** (Settings > Language & Dictionaries > Dictionaries).
2. Koppints az **English** sorra. *Ezen az oldalon még a régi szótárad neve látszik, ez rendben van.*
3. A megnyíló listában válaszd ezt: **Angol-magyar szótár 2.2**, majd **OK**.

Kész! Nyiss meg egy angol könyvet, és tartsd rajta az ujjad egy szón.

## Kobóra is van

Ugyanez a szótár Kobo olvasóra is elérhető. A letöltés és a telepítés leírása [ezen az oldalon](https://github.com/Mrlouder/angol-magyar-kindle-szotar/releases/tag/kobo-proba) van.

## Ha valami nem működik

| Mi a gond? | Mit tegyél? |
|---|---|
| A számítógép nem látja a Kindle-t | Próbálj másik kábelt, mert sok kábel csak töltésre jó. Oldd fel a Kindle képernyőjét is. |
| Nincs ott a szótár a listában | Várj pár percet, majd indítsd újra a Kindle-t. |
| Olvasás közben másik szótár jelenik meg | A felugró ablakban koppints a szótár nevére, és válaszd ezt. |
| Egy könyvben egyáltalán nem működik | A könyv nyelve valószínűleg nem angolra van állítva. |
| Telefonon szeretném használni | Sajnos a telefonos Kindle alkalmazásba nem lehet saját szótárat tenni. |

Hibás vagy hiányzó szót találtál? [Írd meg itt](https://github.com/Mrlouder/angol-magyar-kindle-szotar/issues/new) (ehhez ingyenes GitHub-fiók kell).

## Mi van benne?

- 160 ezer magyarra fordított szó és kifejezés
- további 75 ezer ritka szó rövid angol magyarázattal
- ragozott alakok: a *went* szónál a *go*, a *mice* szónál a *mouse* is megjelenik
- szleng és hétköznapi kifejezések, trágárok is, jelölve
- 12 ezer szónál példamondat, magyar fordítással

A szótár nagyrészt szabad adatbázisokból, géppel készült, ezért előfordulhatnak benne hibák.

**Rövidítések:** fn = főnév, mn = melléknév, hsz = határozószó, → = a szó egy másik szó ragozott alakja, ▸ = példamondat, • = gyakori kifejezések, ≈ = rokon értelmű szó.

## Források és licenc

- [FreeDict English-Hungarian](https://freedict.org/), Vonyó Attila szótára (GPL 2.0 vagy újabb)
- angol és magyar [Wikiszótár](https://hu.wiktionary.org/) (CC BY-SA 4.0), az angol anyag a [kaikki.org](https://kaikki.org/) feldolgozásával
- a magyar [Wikipédia](https://hu.wikipedia.org/) címszópárjai (CC BY-SA 4.0)
- [Tatoeba](https://tatoeba.org/) példamondatok (CC BY 2.0)
- saját kiegészítések és javítások

Az adatok válogatva, átszerkesztve kerültek a szótárba. Az egész a [GNU GPL 3.0](LICENSE) szerint szabadon használható, módosítható és továbbadható. Garancia nincs rá. A projekt nem áll kapcsolatban az Amazonnal, a Kindle az Amazon védjegye.

<details>
<summary>Fejlesztőknek: a szótár újraépítése</summary>

Kell hozzá Windows, Python 3, a Pillow csomag és a `kindlegen.exe`, amely a [Kindle Previewer 3](https://www.amazon.com/Kindle-Previewer/b?node=21381691011) része. A `kindlegen.exe` fájlt másold a `forras` mappába, majd ott futtasd: `python -X utf8 epites.py`.

A Kobo-változathoz a [dictgen](https://github.com/pgaskin/dictutil) kell: `python -X utf8 kobo.py <a dictgen.exe útvonala>`.

- `szotar_adat.json.xz`: a teljes szótári adat
- `kezi_szavak.txt`: kézzel felvett szavak
- `kezi_javitasok.txt`: teljes szócikket felülíró javítások
- `szleng.txt`: szleng

</details>

---

**In English:** a free English-Hungarian dictionary for Kindle e-readers (235,000 entries, inflected forms, slang, example sentences). [Download the .mobi file](https://github.com/Mrlouder/angol-magyar-kindle-szotar/releases/latest/download/Angol-magyar-szotar.mobi), copy it to the `documents\dictionaries` folder of your Kindle over USB, then pick it under Settings > Language & Dictionaries > Dictionaries > English. A [Kobo version](https://github.com/Mrlouder/angol-magyar-kindle-szotar/releases/tag/kobo-proba) is also available.
