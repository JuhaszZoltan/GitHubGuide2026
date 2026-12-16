# 1. fejezet: verziókezelés és Git

| | |
|---|---|
| **Témakör** | Mi a verziókezelés, mire jó; mi a Git; alapfogalmak: repó, commit, ág, `.gitignore` |
| **Előfeltétel** | nincs |
| **Időigény** | 10 perc olvasás |

Ez az útmutató azt mutatja meg lépésről lépésre, hogyan kerül a programod a saját gépedről a GitHubra, és hogyan éri el ott az oktatód. Semmit nem veszünk ismertnek: ha még soha nem használtál Gitet, akkor is végig tudod csinálni. Az első két fejezet az alapokat tisztázza: mi a **Git**, mi a **GitHub**, és mi a különbség a kettő között. A kettőt sokan összekeverik, pedig aki ezt az egyet érti, annak a többi fejezet lépései maguktól értelmet kapnak.

<div class="decision">

**Ha nem most kezded**: ha a Git és a GitHub fogalmai már ismerősek, és van GitHub-fiókod, amelybe be tudsz lépni, folytasd a fejlesztőkörnyezeted fejezeténél: Visual Studio Code-nál a 3., Visual Studiónál az 5. fejezetnél. Ha a fogalmak ismerősek, de fiókod még nincs, a 2.2. résznél folytasd.

</div>

## 1.1. Mi a verziókezelés, és miért kell?

Biztosan láttál már ilyen mappát:

```text
beadando.zip
beadando_javitott.zip
beadando_vegleges.zip
beadando_vegleges_2.zip
beadando_vegleges_EZ_A_JO.zip
```

Ez is verziókezelés, csak kézzel, és rosszul: nem tudod, melyik fájlban mi változott, melyik a legfrissebb, és ha kiderül, hogy a tegnapi változat még működött, nem tudod visszahozni.

A **verziókezelő** (version control system) olyan program, amely ezt a munkát elvégzi helyetted. A projektednek **egyetlen mappája** van, a korábbi állapotokat pedig a program tartja számon. Amit ettől kapsz:

- **Előtörténet.** Minden mentett állapot megmarad: mikor készült, ki készítette, és mit írt róla.
- **Összehasonlítás.** Bármelyik két állapot között megnézheted, pontosan mely sorok változtak.
- **Visszalépés.** Ha elrontottál valamit, visszatérhetsz egy korábbi, működő állapothoz (9. fejezet).
- **Biztonsági másolat.** A projekt az előtörténetével együtt feltölthető egy szerverre: ha a géped elromlik, a munkád megvan.
- **Közös munka.** Többen dolgozhattok ugyanazon a projekten úgy, hogy nem írjátok felül egymás munkáját.

A szoftverfejlesztésben ez nem választható kiegészítő: a szakmában gyakorlatilag minden csapat verziókezelővel dolgozik.

## 1.2. Mi a Git?

A **Git** a legelterjedtebb verziókezelő program. Ingyenes és nyílt forráskódú; 2005-ben Linus Torvalds készítette a Linux fejlesztéséhez, azóta a szoftveripar közös eszköze lett.

A legfontosabb, amit tudnod kell róla:

- A Git **a saját gépeden fut**. Program, nem weboldal.
- **Internet nélkül is működik.** A mentett állapotok a gépeden vannak, a projekted mappájában.
- **Nem kell hozzá fiók.** Annyit kér, hogy mondd meg a nevedet és az e-mail-címedet, mert ezeket odaírja a mentéseid mellé (ez a Git „névjegye”).
- **Kétféleképpen használhatod:** parancsokkal egy terminálban (`git status`, `git commit`…), vagy egy fejlesztőkörnyezet gombjaival és menüivel. A Visual Studio Code és a Visual Studio felülete a háttérben ugyanezeket a Git-parancsokat adja ki helyetted.

A Gitet a legtöbb gépre külön kell telepíteni. Hogy a te gépeden megvan-e, és hogyan ellenőrizd, azt a fejlesztőkörnyezetek fejezetei mutatják meg.

## 1.3. Alapfogalmak

| fogalom | mit jelent |
|---|---|
| **tároló** (repository, röviden **repó**) | A projekted mappája, amelyet a Git figyel, a teljes előtörténetével együtt. Az előtörténetet a Git a mappában lévő rejtett `.git` mappában tárolja: ehhez soha ne nyúlj kézzel. |
| **véglegesítés** (commit) | Egy mentett állapot a repóban: „így állt a projekt ekkor”. Tartozik hozzá időpont, szerző és egy rövid üzenet. |
| **commit üzenet** (commit message) | Egy mondat arról, mit csináltál: `3. feladat kész`, `Beolvasás javítva`. Üzenet nélkül nincs commit. |
| **előtörténet** (history) | A repó commitjainak sora, a legelsőtől a legutóbbiig. |
| **ág** (branch) | A commitok egy sora, saját névvel. Az alapág neve `main` vagy `master`. Amíg egyedül dolgozol, elég ez az egy; a több ágról a 8. fejezet szól. |
| **`.gitignore`** | Szöveges fájl a repó gyökerében: azt sorolja fel, amit a Git **ne** figyeljen (például a fordítás melléktermékeit). |

<div class="decision">

**Egy hasonlat**: a commit olyan, mint a játékokban a **mentési pont** (checkpoint). Amikor eljutottál valameddig, elmented az állást; ha később elrontasz valamit, ehhez a ponthoz bármikor visszatérhetsz. Minél gyakrabban mentesz, annál kevesebbet veszíthetsz.

</div>

## 1.4. Mentés és commit: nem ugyanaz

A fájl **mentése** (**Ctrl + S**) és a **commit** két külön dolog:

| | mit csinál? | milyen gyakran? |
|---|---|---|
| **mentés** | A szerkesztőben lévő szöveget kiírja a fájlba. A fájl korábbi tartalma elvész. | folyamatosan |
| **commit** | A projekt összes fájljának pillanatnyi állapotát elteszi az előtörténetbe. A korábbi commitok megmaradnak. | amikor egy értelmes lépés elkészült (egy feladat, egy javítás) |

```text
dolgozol a fájlokon  →  mentés  →  commit (egy állapot az előtörténetben)
```

<div class="trap">

**Tipikus hiba**: úgy commitolsz, hogy a fájlokat nem mentetted el. A Git azt látja, ami a **fájlban** van, nem azt, ami a szerkesztő ablakában. Commit előtt ments el mindent.

</div>
