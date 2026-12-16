# 3. fejezet: GitHub a VS Code felületéről

| | |
|---|---|
| **Témakör** | bejelentkezés a GitHub-fiókkal; a Git névjegye; repó létrehozása meglévő mappából; első feltöltés; módosítás feltöltése; mappák a repóban; `.gitignore`; otthoni folytatás |
| **Előfeltétel** | GitHub-fiók (2. fejezet); Visual Studio Code; egy mappa a munkáddal (a példában egy Python-program) |
| **Időigény** | első alkalommal 30–45 perc, utána egy feltöltés fél perc |

Ez a fejezet annak szól, aki Visual Studio Code-ban dolgozik: Python-programokon, vagy HTML-, CSS- és JavaScript-fájlokon. Ebben a fejezetben mindent a VS Code **Source Control** nézetéből végzel el, egérrel. A 4. fejezet ugyanezt az utat járja végig parancsokkal, a beépített terminálból. A kettő ugyanazt a Gitet használja: amit az egyikben megcsinálsz, azt a másik is látja.

A példában a mappa neve `flower-shop`, benne egyetlen program, a `main.py`. A saját munkádnál a saját mappádat és a saját fájljaidat használd.

## 3.0. Előkészület: van-e Git a gépen?

A Visual Studio Code a verziókezeléshez a gépre telepített **Git** programot használja; a VS Code telepítője ezt nem hozza magával.

1. Indítsd el a VS Code-ot, és nyiss terminált: **Terminal → New Terminal**.
2. Írd be: `git --version`, és nyomj Entert.

```text
PS …\flower-shop> git --version
git version 2.47.0.windows.2
```

Ha verziószámot látsz, a Git megvan, mehetsz tovább. Ha a terminál azt írja, hogy a `git` parancsot nem ismeri, telepítened kell:

1. Töltsd le a telepítőt innen: <https://git-scm.com/downloads> (Windows).
2. Futtasd. A telepítő sok kérdést tesz fel; mindegyiknél megfelel az alapbeállítás, elég a **Next** gombot nyomni.
3. A telepítés után **zárd be és indítsd újra a VS Code-ot**, különben nem találja meg a Gitet.

<div class="trap">

**Tipikus hiba**: a GitHub Desktop program nem helyettesíti a Gitet. A VS Code-nak akkor is a Git kell, ha a GitHub Desktop már fent van a gépen.

</div>

A Git for Windows telepítője a **Git Credential Manager** nevű segédprogramot is felteszi. Ez jegyzi meg a gépen a GitHub-bejelentkezésedet, hogy ne kelljen minden feltöltésnél újra belépned. Az első feltöltésnél találkozhatsz az ablakával (3.3. és 4.5. rész).

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A terminálba beírod: `git --version` | megjelenik a verziószám, például `git version 2.47.0.windows.2` |
| A bal szélső sávon a **Source Control** ikonra kattintasz (**Ctrl+Shift+G**) | megnyílik a Source Control nézet, és nem a Git telepítését ajánlja |

## 3.1. Bejelentkezés a GitHub-fiókkal

A VS Code akkor kér bejelentkezést, amikor először van rá szüksége: az első feltöltésnél (3.3. rész). A bejelentkezés a böngészőn át vezet, néhány egymást követő ablakon keresztül. Itt előre látod mindet, hogy feltöltés közben ne érjen meglepetés.

1. A VS Code-ban felugrik egy kérdés: **The extension 'GitHub' wants to sign in using GitHub.** Válaszd az **Allow** gombot.

<p class="figure"><img src="img/vscode/01-sign-in-allow.png" style="width: 42%" alt="A VS Code kérdése: The extension GitHub wants to sign in using GitHub, alatta az Allow és a Cancel gomb"></p>

2. Megnyílik a böngésző a GitHub oldalán. Ha a böngészőben még nem vagy belépve, itt add meg a GitHub-felhasználóneved és a jelszavad. Ha már be vagy lépve, a GitHub megmutatja, melyik fiókkal (**Signed in as …**): ha ez a tiéd, kattints a **Continue** gombra.
3. A következő oldalon a GitHub megkérdezi, engedélyezed-e, hogy a Visual Studio Code hozzáférjen a fiókodhoz (**Authorize Visual Studio Code**). Kattints a zöld **Authorize Visual-Studio-Code** gombra. Előfordul, hogy a GitHub ezután még egyszer elkéri a jelszavadat (**Confirm access**): ez biztonsági ellenőrzés, add meg.

<p class="figure"><img src="img/vscode/02-browser-authorize.png" style="width: 50%" alt="A GitHub Authorize Visual Studio Code oldala, bekeretezve a zöld Authorize Visual-Studio-Code gomb"></p>

4. A böngésző egy **Launching Visual Studio Code** feliratú oldalra jut, és megkérdezi, megnyithatja-e a hivatkozást a Visual Studio Code alkalmazással. A kérdés szövege a böngészőtől és a nyelvétől függ: a képen magyar nyelvű Firefox látszik (**Hivatkozás megnyitása**), angol nyelvű Chrome-ban a gomb felirata például **Open Visual Studio Code**. Válaszd a megnyitást.

<p class="figure"><img src="img/vscode/03-browser-open-vscode.png" style="width: 46%" alt="A Launching Visual Studio Code oldal, fölötte a böngésző kérdése a Hivatkozás megnyitása gombbal"></p>

5. Visszakerülsz a VS Code-ba, és a feltöltés folytatódik. Ha a VS Code itt még rákérdez, megnyithatja-e a kiegészítő a hivatkozást (**Allow 'GitHub' extension to open this URI?**), válaszd az **Open** gombot.

Kész. Hogy be vagy-e jelentkezve, azt a bal szélső sáv alján, az **Accounts** ikonra kattintva látod (az ikon bejelentkezés előtt egy emberalak, utána a profilképed): a menü tetején ott áll a GitHub-felhasználóneved, mellette zárójelben: **(GitHub)**.

<p class="figure"><img src="img/vscode/04-accounts-menu.png" style="width: 46%" alt="Az Accounts menü, a tetején a bejelentkezett fiók neve és a GitHub szó zárójelben"></p>

<div class="trap">

**Tipikus hiba**: a böngészőben valaki más van belépve a GitHubra, és te az ő nevében engedélyezed a hozzáférést. Mielőtt a zöld gombra kattintasz, nézd meg, kinek a nevét mutatja a GitHub (**Signed in as …**, az engedélykérő oldalon pedig: *wants to access your … account*). Ha nem a tiéd, válaszd a **Use a different account** sort, és lépj be a sajátoddal.

</div>

<div class="decision">

**Ha a böngésző nem visz vissza a VS Code-ba**: a VS Code jobb alsó sarkában, az állapotsoron megjelenik a **Signing in to github.com...** felirat. Kattints rá, és a megjelenő mezőbe másold be azt a kódot (authorization token), amelyet a böngésző oldala mutat.

</div>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A bal alsó **Accounts** ikonra kattintasz | a listában a saját GitHub-felhasználóneved áll |

## 3.2. A Git névjegye: `user.name` és `user.email`

Minden commitba belekerül, **ki** készítette: egy név és egy e-mail-cím. Ez a Git névjegye. Fontos különbség:

- a **bejelentkezés** (3.1. rész) azt dönti el, hogy feltölthetsz-e a GitHubra;
- a **névjegy** azt, hogy a commitjaid mellett milyen név áll.

A kettő független egymástól: a bejelentkezés nem állítja be a névjegyet. A VS Code-ban a névjegyhez nincs gomb, a terminálból kell beállítani, egyszer.

1. Nyiss terminált: **Terminal → New Terminal**.
2. Írd be egymás után a két parancsot, a saját adataiddal:

```text
git config --global user.name "Teszt Elek"
git config --global user.email "teszt.elek@email.com"
```

3. Ellenőrizd:

```text
PS …\flower-shop> git config --global --list
user.name=Teszt Elek
user.email=teszt.elek@email.com
```

A névnek és a címnek idézőjelben kell állnia. E-mail-címnek azt add meg, amellyel a GitHubra regisztráltál: a GitHub ebből tudja a commitot a fiókodhoz kötni.

<div class="decision">

**Mit jelent a `--global`?** Azt, hogy a beállítás a gép **minden** repójára érvényes, amelyet ez a Windows-felhasználó használ: egyszer kell megadnod, nem repónként.

</div>

<div class="trap">

**Tipikus hiba**: ha a névjegy hiányzik, a VS Code az első commitnál hibaüzenetet ad: **Make sure you configure your "user.name" and "user.email" in git.** Ilyenkor nem a jelszavaddal van baj: add ki a fenti két parancsot, és commitolj újra.

</div>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `git config --global --list` | a listában ott a `user.name` és a `user.email` sor a te adataiddal |

## 3.3. Repó létrehozása a meglévő mappából, első feltöltés

**Cél**: a géped egyik mappájából Git-repó lesz, és a tartalma felkerül a GitHubra egy új, privát repóba.

1. Nyisd meg a mappát: **File → Open Folder…**, és válaszd ki a `flower-shop` mappát. Ha a VS Code megkérdezi, megbízol-e a mappa szerzőiben, válaszd a **Yes, I trust the authors** gombot: ez a saját mappád.

<div class="trap">

**Tipikus hiba**: nem a program mappáját nyitod meg, hanem egy fölötte lévőt (például a teljes `Dokumentumok` mappát), vagy csak egyetlen fájlt. A repó az a mappa lesz, amelyet megnyitottál, minden almappájával együtt. Mindig azt a mappát nyisd meg, amelyet fel akarsz tölteni.

</div>

2. Hozz létre a mappában egy új fájlt `.gitignore` néven (ponttal kezdődik, kiterjesztése nincs), ezzel a két sorral, és mentsd el:

```text
__pycache__/
.venv/
```

Ez a fájl mondja meg a Gitnek, mit **ne** töltsön fel. A magyarázata a 3.7. részben van; most elég, hogy ott legyen.

3. Kattints a bal szélső sávon a **Source Control** ikonra (**Ctrl+Shift+G**), majd az **Initialize Repository** gombra.

<p class="figure"><img src="img/vscode/05-initialize-repository.png" style="width: 50%" alt="A Source Control nézet repó nélküli mappánál; bekeretezve a Source Control ikon és az Initialize Repository gomb, lejjebb a Publish to GitHub gomb"></p>

Ezzel a mappából helyi repó lett: a Git mostantól figyeli a tartalmát. A nézetben a **Changes** felirat alatt megjelennek a fájljaid, mindegyik mellett egy **U** betű (*untracked*: a Git látja, de még nem követi). Az állapotsor bal szélén megjelenik az ág neve: `main`.

4. Írd be felülre, az ① **Message** mezőbe, mit tartalmaz ez a változat, például: `Első változat`. Utána kattints a ② **Commit** gombra. A ③ **U** betűk a még nem követett fájlokat jelzik.

<p class="figure"><img src="img/vscode/06-first-commit.png" style="width: 46%" alt="A Source Control nézet: a kitöltött Message mező, alatta a Commit gomb, a Changes listában a két fájl U jelöléssel"></p>

5. Ha a VS Code megkérdezi: **There are no staged changes to commit. Would you like to stage all your changes and commit them directly?**, válaszd a **Yes** gombot. (A kérdés azt jelenti: nem jelölted ki külön, mely fájlok kerüljenek a commitba, ezért mindet beleteszi.)

Elkészült az első commit, de egyelőre csak a te gépeden van meg.

<div class="trap">

**Tipikus hiba**: üres **Message** mezővel kattintasz a **Commit** gombra. Ilyenkor a VS Code megnyit egy `COMMIT_EDITMSG` nevű fület, és ott várja az üzenetet. Írd be az első sorba, majd kattints a szerkesztő jobb alsó sarkában megjelenő **Commit** gombra. A mellette lévő **✕** megszakítja a commitot (*Commit operation was cancelled due to empty commit message.*). Ilyenkor semmi nem vész el: a fájljaid a **Staged Changes** csoportba kerülnek, írd be az üzenetet a **Message** mezőbe, és commitolj újra.

</div>

<p class="figure"><img src="img/vscode/07-commit-editmsg.png" style="width: 90%" alt="A COMMIT_EDITMSG fül a Git magyarázó soraival; a szerkesztő jobb alsó sarkában bekeretezve a Commit és a bezáró gomb"></p>

6. A **Commit** gomb helyén most a **Publish Branch** gomb áll. Kattints rá. Ha még nem vagy bejelentkezve, most jön a 3.1. rész ablaksora.

<p class="figure"><img src="img/vscode/08-publish-branch.png" style="width: 46%" alt="A Source Control nézet az első commit után: a Commit gomb helyén a Publish Branch gomb"></p>

7. Felül megjelenik egy lista: az ① mezőben a repó neve áll (a mappa neve, átírhatod), alatta két lehetőség:
   - **Publish to GitHub private repository**: csak te látod, és akit meghívsz;
   - **Publish to GitHub public repository**: bárki látja az interneten.

   Válaszd a ② **private** sort. (Mindig azt válaszd, amit az oktatód kér; a láthatóság később is átállítható, lásd a 7.3. részt.)

<p class="figure"><img src="img/vscode/09-publish-private-public.png" style="width: 70%" alt="A lista: felül a repó neve, alatta a Publish to GitHub private repository és a Publish to GitHub public repository sor"></p>

8. A VS Code létrehozza a repót a GitHubon, és feltölti a commitodat. A feltöltést maga a Git végzi, ezért közben felugorhat a Git saját bejelentkező ablaka is (Git Credential Manager, 4.5. rész). Ha megjelenik, jelentkezz be benne ugyanazzal a GitHub-fiókkal; ha ezen a gépen már megtetted, nem jön elő.

9. A jobb alsó sarokban üzenet jelzi, hogy a feltöltés sikerült (**Successfully published the "…/flower-shop" repository to GitHub.**); az **Open on GitHub** gombja megnyitja a repót a böngészőben. Ha az értesítés eltűnt, mielőtt rákattintottál volna, az állapotsor jobb szélén a csengő ikon újra megmutatja.

<p class="figure"><img src="img/vscode/10-published-notification.png" style="width: 54%" alt="Az értesítés a sikeres feltöltésről, jobb alsó sarkában az Open on GitHub gomb"></p>

<div class="decision">

**Rövidebb út**: a 3. lépésnél az **Initialize Repository** mellett ott a **Publish to GitHub** gomb is. Ez egy lépésben elvégzi a repó létrehozását, az első commitot és a feltöltést. Most azért mentünk a hosszabb úton, hogy lásd, mi történik: mostantól minden feltöltés ugyanebből a két mozdulatból áll (commit, majd feltöltés).

</div>

<div class="decision">

**Ha a VS Code megkérdezi, futtassa-e időnként a `git fetch` parancsot** (*Would you like Visual Studio Code to periodically run "git fetch"?*), válaszd a **No** gombot. A kérdés arról szól, hogy a VS Code a háttérben időnként megnézze-e, van-e új változat a GitHubon. Egyedül dolgozva erre nincs szükség.

</div>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnézed a Source Control nézetet | a **Changes** lista üres, nincs feltöltésre váró változás |
| Megnézed az állapotsor bal szélét | az ág neve áll ott: `main` |
| Az értesítésben az **Open on GitHub** gombra kattintasz | a böngészőben megnyílik a repód |

## 3.4. Ellenőrzés a böngészőben

Amit nem láttál a GitHubon, az nincs feltöltve. Minden beadás előtt nézd meg a repót a böngészőben is.

1. Nyisd meg a repót: `https://github.com/<felhasználónév>/flower-shop`.
2. Ellenőrizd a három dolgot:
   - ① a repó neve mellett a **Private** (vagy **Public**) felirat az, amit akartál;
   - ② a fájllistában ott a `main.py` és a `.gitignore`;
   - ③ a fájllista fölött az utolsó commit üzenete az, amit az előbb beírtál (`Első változat`).

<p class="figure"><img src="img/vscode/11-github-repo-first.png" style="width: 92%" alt="A flower-shop repó főoldala a GitHubon: a név mellett Private felirat, a fájllistában a .gitignore és a main.py, fölötte az Első változat üzenet"></p>

Ha a repó **privát**, most vedd fel az oktatódat közreműködőnek: 7.2. rész. A repó főoldaláról és a link elküldéséről a 7.1. rész szól.

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod a repót a böngészőben | látod a fájljaidat és az `Első változat` üzenetet |
| A repó címét megnyitod egy privát böngészőablakban (ahol nem vagy bejelentkezve) | privát repónál 404-es oldalt kapsz: aki nincs belépve és nincs meghívva, nem látja |

## 3.5. Módosítás utáni feltöltés: commit és push

**Cél**: a programodon változtattál, és a változást feltöltöd. Ezt a kört fogod a leggyakrabban megtenni.

1. Írj át valamit a `main.py` fájlban, és mentsd el (**Ctrl+S**). A fájl neve mellett megjelenik egy **M** betű (*modified*: módosult), a **Source Control** ikonon pedig egy szám: ennyi fájl változott.
2. Nyisd meg a Source Control nézetet. A **Changes** listában kattints a `main.py` sorára: megnyílik az összehasonlítás (a fül neve: **main.py (Working Tree)**), ① balra a régi, ② jobbra az új változat. A piros hátterű sorok a régi változatból kikerültek, a zöld hátterűek újak. Itt látod, pontosan mit töltesz fel.

<p class="figure"><img src="img/vscode/12-diff.png" style="width: 92%" alt="Az összehasonlító nézet: balra a main.py régi változata piros, jobbra az új változata zöld kiemelésekkel"></p>

3. Írd be a **Message** mezőbe, mi változott (például: `Árak kiírása`), és kattints a **Commit** gombra. Ha a VS Code megint rákérdez (*stage all your changes*), a válasz most is **Yes**.
4. A gomb felirata most **Sync Changes**, mellette egy szám és egy felfelé mutató nyíl (**1↑**): ennyi commit vár feltöltésre. Kattints rá.

<p class="figure"><img src="img/vscode/13-sync-changes.png" style="width: 46%" alt="A Source Control nézet a második commit után: Sync Changes gomb 1 felfelé nyíllal, alul a Graph részben a két commit"></p>

A kép alján a **Graph** rész ugyanezt mutatja: az `Árak kiírása` commit még csak a te gépeden van meg (**main**), a GitHubon az `Első változat` az utolsó (**origin/main**).

5. Ha a VS Code megerősítést kér (**This action will pull and push commits from and to "origin/main".**), válaszd az **OK** gombot. A *Sync* két lépés egyben: előbb letölti, ami a GitHubon újabb (pull), utána feltölti a te commitjaidat (push).

<div class="decision">

**Egy kattintással**: a **Commit** gomb jobb szélén lévő kis nyíl lenyit egy listát. A **Commit & Push** a commit után rögtön fel is tölt, a **Commit & Sync** előtte le is tölt. Ha már érted a két lépést, nyugodtan használd ezeket.

</div>

<div class="trap">

**Tipikus hiba**: a commit megvan, a feltöltés elmarad. A commit csak a saját gépeden ment; a GitHubra a **Sync Changes** (vagy a push) viszi fel. Amíg a gombon szám és nyíl áll, a munkád nincs fent.

</div>

<div class="trap">

**Tipikus hiba**: megijedsz, mert a feltöltés bejelentkezést vagy megerősítést kér. Ha a gépen közben lejárt vagy törlődött a bejelentkezésed, a feltöltés előtt újra megjelenhet a 3.1. rész ablaksora, vagy a Git Credential Manager ablaka (4.5. rész). Ez nem hiba: jelentkezz be a saját fiókoddal, és a feltöltés folytatódik. Ha a feltöltés szó nélkül megáll, a Source Control nézet **…** (More Actions) menüjében a **Show Git Output** megmutatja, mit üzent a Git.

</div>

**Milyen legyen a commit üzenete?** Rövid, és azt mondja meg, mi változott: `Árak kiírása`, `Hibás összegzés javítva`, `data mappa a virágok adataival`. A `javítás`, az `asd` és a `végleges2` egy hét múlva neked sem mond semmit.

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A feltöltés után megnézed a gombot | újra **Commit** a felirata, szám és nyíl nélkül |
| Frissíted a repó oldalát a böngészőben (**F5**) | a fájllista fölött az új commit üzenete áll |

## 3.6. Mappák a repóban: `data` és `docs`

**Cél**: a repóba bekerül egy `data` mappa az adatfájloknak és egy `docs` mappa a leírásoknak.

VS Code-ban a megnyitott mappa maga a repó gyökere, ezért mindkét mappa közvetlenül ide kerül, a `main.py` mellé.

1. Az **Explorer** nézetben (**Ctrl+Shift+E**) vidd az egeret a mappa neve fölé, és kattints az ① **New Folder…** ikonra. A név: `data`.
2. Ugyanígy hozd létre a `docs` mappát.
3. Tegyél mindkettőbe legalább egy fájlt: a `data` mappába az adatfájlt (például `flowers.txt`), a `docs` mappába egy rövid leírást (például `notes.md`).

<p class="figure"><img src="img/vscode/14-explorer-folders.png" style="width: 50%" alt="Az Explorer nézet: a New Folder ikon bekeretezve, a data és a docs mappa a fájljaival zöld színnel és U jelöléssel, a __pycache__ mappa halványan"></p>

Az új, még nem követett fájlok zöld színnel és ② **U** betűvel látszanak. A ③ `__pycache__` mappa halványabb a többinél: azt a `.gitignore` kizárja (3.7. rész).

<div class="trap">

**Tipikus hiba**: üres mappát próbálsz feltölteni. A Git fájlokat követ, mappákat nem: amíg egy mappában nincs fájl, a Source Control nézetben meg sem jelenik, és a GitHubon sem lesz ott. Ha egy mappát egyelőre üresen szeretnél feltölteni, tegyél bele egy rövid `README.md` fájlt, amely leírja, mi kerül majd oda.

</div>

4. Commit és feltöltés, ahogy a 3.5. részben: üzenet (például `data és docs mappa`), **Commit**, **Sync Changes**.

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Frissíted a repó oldalát a böngészőben | a fájllistában ott a `data` és a `docs` mappa, belül a fájlokkal |

## 3.7. Mi nem kerül fel, és miért: a `.gitignore`

A mappádban olyan fájlok is keletkeznek, amelyeket nem te írtál, és amelyeknek semmi keresnivalójuk a repóban:

- `__pycache__`: ide teszi a Python a programjaid előre lefordított változatát. Magától keletkezik, amikor egy saját modult importálsz, és bármikor újra elkészül.
- `.venv`: virtuális környezet a telepített csomagokkal. Ha a programodhoz nem telepítettél csomagot, ilyen mappád nincs; ha van, több ezer fájl lehet benne.

Ha HTML-, CSS- és JavaScript-fájlokkal dolgozol, és nem telepítettél csomagokat, ilyen melléktermék nem keletkezik. Ha telepítettél (például az `npm` programmal), a `node_modules` mappa ugyanilyen: sok ezer fájl, amelyet nem töltünk fel.

A `.gitignore` fájl sorai megmondják a Gitnek, mit hagyjon figyelmen kívül. A 3.3. részben ezt hoztad létre:

```text
__pycache__/
.venv/
```

A sor végi `/` azt jelenti: mappa, a teljes tartalmával. Amit a `.gitignore` kizár, az a VS Code Explorer nézetében halványabb színnel látszik, és a Source Control **Changes** listájában nem jelenik meg.

<div class="decision">

**Új kizárás egérrel**: ha a **Changes** listában olyan fájlt látsz, amelyet nem akarsz feltölteni, kattints rá jobb gombbal, és válaszd az **Add to .gitignore** sort.

</div>

<div class="trap">

**Tipikus hiba**: jelszó, kulcs vagy személyes adat kerül a repóba. Ami egyszer felkerült, az a repó történetében akkor is megmarad, ha később kitörlöd a fájlt. Jelszót, API-kulcsot, mások személyes adatait tartalmazó fájlt még privát repóba se tölts fel: vedd fel a `.gitignore` fájlba, mielőtt commitolsz.

</div>

<div class="trap">

**Tipikus hiba**: azt várod, hogy a `.gitignore` utólag kiveszi, ami már fent van. A kizárás csak azokra a fájlokra hat, amelyeket a Git még nem követ. Ha a `__pycache__` már felkerült, a 4.8. részben találod, hogyan veheted ki a repóból úgy, hogy a gépeden megmarad.

</div>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnézed a repót a böngészőben | a fájllistában nincs `__pycache__` és nincs `.venv` |

## 3.8. Otthoni folytatás: klónozás, pull, push

**Cél**: ugyanazon a repón dolgozol az iskolában és otthon. A GitHubon lévő változat a közös pont: mindkét gép onnan tölt le, és oda tölt fel.

**Első alkalom a másik gépen**: klónozás. A klónozás (clone) letölti a teljes repót egy új mappába, és össze is köti a GitHubon lévővel.

1. Indítsd el a VS Code-ot úgy, hogy nincs megnyitva mappa (**File → Close Folder**).
2. A Source Control nézetben kattints a **Clone Repository** gombra, majd a felül megjelenő listában a **Clone from GitHub** sorra. Ha kéri, jelentkezz be (3.1. rész).

<p class="figure"><img src="img/vscode/15-clone-repository.png" style="width: 50%" alt="A Source Control nézet megnyitott mappa nélkül: Open Folder gomb, alatta bekeretezve a Clone Repository gomb"></p>

3. A listából válaszd ki a repódat (`<felhasználónév>/flower-shop`). Ha sok repód van, a mezőbe írva szűkítheted a listát.

<p class="figure"><img src="img/vscode/16-clone-repo-list.png" style="width: 70%" alt="A fiók repóinak listája, a kijelölt sor a flower-shop repó a címével"></p>

4. Megnyílik egy mappaválasztó ablak (a címe: **Choose a folder to clone … into**). Lépj bele abba a mappába, **amelyiken belül** a repót tartani szeretnéd, és kattints a **Select as Repository Destination** gombra. A VS Code ezen belül hozza létre a `flower-shop` mappát.

<p class="figure"><img src="img/vscode/17-clone-destination.png" style="width: 88%" alt="A mappaválasztó ablak, alul bekeretezve a Select as Repository Destination gomb"></p>

5. A kérdésre (**Would you like to open the repository?**) válaszd az **Open** gombot.

A klónban nincs `__pycache__` mappa: a `.gitignore` miatt fel sem került a GitHubra, így le sem jön. Ha kell, a Python újra létrehozza.

Ezen a gépen is be kell állítanod a névjegyet (3.2. rész), ha még nem tetted meg.

**Minden további alkalom**: három lépés.

1. **Munka előtt**: pull. Nyisd meg a mappát, és a Source Control nézet **…** (More Actions) menüjében válaszd a **Pull** sort. Ez letölti, amit a másik gépről feltöltöttél.
2. **Dolgozol.**
3. **Munka után**: commit és push, ahogy a 3.5. részben.

<div class="trap">

**Tipikus hiba**: kimarad a munka előtti pull. Ha úgy kezdesz dolgozni, hogy a GitHubon újabb változat van, mint a gépeden, a feltöltésnél a két változatot össze kell fésülni. Ha ugyanazt a sort mindkét helyen átírtad, ütközés (conflict) lesz, és neked kell eldöntened, melyik marad. A munka előtti pull ezt megelőzi.

</div>

<div class="trap">

**Tipikus hiba**: klónozás helyett zipet töltesz le. A GitHub **Code → Download ZIP** gombja csak a fájlokat adja, a repót nem: a kicsomagolt mappából nem tudsz visszatölteni. Ha folytatni akarod a munkát, klónozz.

</div>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A klónozás után megnézed az Explorert | ott vannak a fájljaid és a mappáid |
| A másik gépen feltöltesz egy változást, ezen a gépen **Pull** | a változás megjelenik a fájlban |

## 3.9. Kijelentkezés a VS Code-ból

Így veszed ki a GitHub-fiókodat a VS Code-ból. Erre akkor van szükség, ha a gépet mások is ugyanazzal a Windows-felhasználóval használják (7.4. rész).

1. Kattints a bal szélső sáv alján az **Accounts** ikonra.
2. Vidd az egeret a felhasználóneved sorára (**<felhasználónév> (GitHub)**), és a megnyíló almenüben válaszd a **Sign Out** sort.
3. A VS Code megerősítést kér (**The account '…' has been used by: GitHub. Sign out from these extensions?**): válaszd a **Sign Out** gombot.
4. A többi teendőt (böngésző, Windows Hitelesítőadat-kezelő, a Git névjegye) a 7.4. rész sorolja fel.

<p class="figure"><img src="img/vscode/18-accounts-sign-out.png" style="width: 76%" alt="Az Accounts menü: a fiók sorából nyíló almenüben bekeretezve a Sign Out sor"></p>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az **Accounts** ikonra kattintasz. | A listában nincs ott a felhasználóneved. |

## 3.10. Hibakereső

| Mit látsz? | Mi az oka? | Mit tegyél? |
|---|---|---|
| A Source Control nézet a Git letöltését ajánlja. | Nincs Git a gépen, vagy a telepítés óta nem indítottad újra a VS Code-ot. | 3.0. rész. |
| A Source Control nézetben nincs **Initialize Repository** gomb, csak **Open Folder**. | Nincs megnyitva mappa. | **File → Open Folder…** |
| **Make sure you configure your "user.name" and "user.email" in git.** | Hiányzik a Git névjegye. | 3.2. rész. |
| Megnyílt egy `COMMIT_EDITMSG` fül. | Üres üzenettel commitoltál. | Írd be az üzenetet az első sorba, majd kattints a szerkesztő jobb alsó sarkában a **Commit** gombra. |
| A **Changes** listában nem változik semmi, pedig dolgoztál. | Nem mentetted el a fájlt, vagy a fájl a megnyitott mappán kívül van. | **Ctrl+S**; ellenőrizd, hová mentetted a fájlt. |
| Az új mappa nem jelenik meg a **Changes** listában. | Üres a mappa. | Tegyél bele egy fájlt (3.6. rész). |
| Feltöltés közben felugrik a Git bejelentkező ablaka (Git Credential Manager), pedig a VS Code-ban be vagy lépve. | A feltöltést a Git végzi, és neki külön kell tudnia, ki vagy. | Jelentkezz be benne a saját fiókoddal (4.5. rész). |
| A GitHubon nincs ott a legutóbbi munkád. | Csak commit volt, feltöltés nem; vagy a feltöltés elakadt egy ablaknál. | **Sync Changes** (3.5. rész). |
| A feltöltés hibát jelez, a szövegben `rejected`. | A GitHubon újabb változat van, mint a gépeden. | **Pull**, utána újra feltöltés (3.8. rész). |
| A feltöltés hibát jelez, a szövegben `403` vagy `Permission denied`. | A gépen valaki más GitHub-fiókja van megjegyezve. | Kijelentkezés (3.9. és 7.4. rész), majd bejelentkezés a saját fiókoddal. |
| A repó nem a te neved alatt jött létre. | Az engedélyezésnél más volt belépve a böngészőben. | 3.1. rész, az első doboz. |
| Az oktatód 404-et lát a linkeden. | A repó privát, és ő nem közreműködő (vagy még nem fogadta el a meghívót). | Vedd fel közreműködőnek (7.2. rész), vagy állítsd publikusra (7.3. rész). |
| A GitHubon ott a `__pycache__` mappa. | Nincs `.gitignore`, vagy később készült, mint az első commit. | 3.7. és 4.8. rész. |
| A feltöltés szó nélkül megáll. | A Git hibát jelzett, de nem láttad. | Source Control → **…** (More Actions) → **Show Git Output**. |

## 3.11. Ellenőrzőlista beadás előtt

- Minden fájlt elmentettem (**Ctrl+S**).
- A Source Control nézet **Changes** listája üres, és a gombon nincs szám és nyíl (nincs feltöltésre váró commit).
- A böngészőben megnyitottam a repót, és a fájllista fölött az utolsó commit-üzenetem áll.
- A repóban ott van minden, amit kértek (`data`, `docs`, a programfájlok), és nincs benne `__pycache__` vagy `.venv`.
- A láthatóság az, amit kértek. Privát repónál az oktatóm szerepel a közreműködők között.
- A **repó** linkjét küldtem el (nem a profilomét), azon a csatornán, amelyet az oktatóm kért.
- Ha a gépet mások is ugyanazzal a Windows-felhasználóval használják: kijelentkeztem (7.4. rész).
