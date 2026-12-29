# Git és GitHub lépésről lépésre

<!-- pdf-cover-begin -->
<!-- pdf-only
<div class="cover-school cover-two">
<div class="cover-inst"><img src="img/crest-verebely.png" alt="A Verebélÿ László Technikum címere"><p>Budapesti Műszaki Szakképzési Centrum<br><strong><a href="https://www.verebelyszki.hu/">Verebélÿ László Technikum</a></strong></p></div>
<div class="cover-inst cover-inst-right"><img src="img/crest-szentgyorgyi.png" alt="A Szent-Györgyi Albert Technikum címere"><p>Nógrád Megyei Szakképzési Centrum<br><strong><a href="https://szentgyorgyi-nmszc.hu/">Szent-Györgyi Albert Technikum</a></strong></p></div>
</div>
<p class="cover-title">Git és GitHub lépésről lépésre</p>
<p class="cover-sub">A fióktól a beadott repóig és a csoportmunkáig<br>Visual Studio Code · Visual Studio 2026</p>
-->

<div class="credits">

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/)

Licenc: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu)

</div>

<!-- pdf-only
<p class="cover-year">2026</p>
-->
<!-- pdf-cover-end -->

## Az útmutatóról

**Mi a cél?** Hogy a programod a saját gépedről biztosan eljusson a GitHubra, és ott az oktatód megtalálja: repót hozol létre a projektedből, a változásokat feltöltöd, a repóba mappákat és fájlokat teszel, privát repónál pedig hozzáférést adsz az oktatódnak. Az utolsó három fejezet azt mutatja meg, hogyan dolgozhattok **többen ugyanazon a repón** úgy, hogy ne írjátok felül egymás munkáját, hogyan állhatsz vissza egy korábbi állapotra, ha valami elromlott, és hogyan osztjátok el és nézitek át egymás munkáját a GitHubon.

**Kinek szól?** Annak, aki Visual Studio Code-ban (például Pythonban vagy webes nyelveken) vagy Visual Studióban (például C#-ban) programozik, és a munkáját GitHubon kell beadnia vagy ott szeretné tárolni. Előismeret nem kell hozzá.

**Hogyan épül fel?**

- **1. fejezet:** mi a verziókezelés, és mi a Git.
- **2. fejezet:** mi a GitHub, miben más, mint a Git; a GitHub-fiók létrehozása.
- **3. fejezet:** minden lépés a Visual Studio Code felületéről, gombokkal és menükkel.
- **4. fejezet:** ugyanez parancsokkal, a Visual Studio Code beépített termináljából.
- **5. fejezet:** minden lépés a Visual Studio felületéről.
- **6. fejezet:** ugyanez parancsokkal, a Visual Studio beépített termináljából.
- **7. fejezet:** amit a GitHub weboldalán kell elvégezned: az oktatód felvétele privát repóhoz, a láthatóság váltása, kijelentkezés közös gépen.
- **8. fejezet:** csoportmunka: ágak, összefésülés, ütközések feloldása, szinkron.
- **9. fejezet:** ha valami elromlott: visszaállás egy korábbi állapotra.
- **10. fejezet:** csapatmunka a GitHubon: feladatok (issue), feladattábla, pull request, kódátnézés.

**Melyik fejezetet olvasd?** Nem kell mindet: válaszd ki a saját utadat.

| Miben dolgozol? | Ezt olvasd el |
|---|---|
| Visual Studio Code | 1–2. fejezet → 3. fejezet (vagy 4.) → 7. fejezet |
| Visual Studio | 1–2. fejezet → 5. fejezet (vagy 6.) → 7. fejezet |
| Csapatban, közös repón | az előzőek után a 8. fejezet |
| Vizsgaremeken vagy hosszabb csapatprojekten | az előzőek után a 8. és a 10. fejezet |
| Elrontottál valamit, és vissza kellene állni | 9. fejezet |

A felületi és a terminálos fejezet (3. és 4., illetve 5. és 6.) ugyanazt tanítja kétféle úton: elég az egyiket végigcsinálnod, de érdemes mindkettőt ismerned. A lépések után álló **Ellenőrizd** táblák megmutatják, honnan tudod, hogy sikerült; a **Tipikus hiba** dobozok azt, amin a legtöbben elakadnak.

**Jelölések.** A **félkövér** szöveg az, amit a képernyőn keresel (menüpont, gomb, mező). Az `ilyen betűvel` írt szöveg az, amit be kell gépelned, vagy amit a program kiír. A `<felhasználónév>` és a `<repónév>` helyére a saját GitHub-felhasználónevedet és a repód nevét írd, a kacsacsőrök nélkül.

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

# 2. fejezet: a GitHub

| | |
|---|---|
| **Témakör** | Mi a GitHub, miben más, mint a Git; távoli repó, push, pull, klónozás; GitHub-fiók létrehozása; publikus és privát repó |
| **Előfeltétel** | e-mail-cím, amelyet el tudsz érni; böngésző |
| **Időigény** | 15–20 perc (fiókkal együtt) |

## 2.1. Mi a GitHub, és miben más, mint a Git?

A **GitHub** egy weboldal (github.com), ahol a Gittel kezelt projektedről másolatot tárolhatsz az interneten. Innen éri el az oktatód, innen töltöd le otthon, és itt dolgozhatsz közösen másokkal.

A Git és a GitHub **nem ugyanaz**, és nem is ugyanattól a készítőtől származik:

| | Git | GitHub |
|---|---|---|
| **Mi ez?** | program | weboldal (internetes szolgáltatás) |
| **Hol van?** | a saját gépeden | az interneten |
| **Mit csinál?** | számon tartja a projekted állapotait (commitok) | tárolja a repód másolatát, és megmutatja másoknak |
| **Kell hozzá internet?** | nem | igen |
| **Kell hozzá fiók?** | nem, csak név és e-mail-cím a commitok mellé | igen: felhasználónév és jelszó |
| **Kié?** | nyílt forráskódú, közösségi fejlesztés | egy cég szolgáltatása (a Microsoft tulajdona); az alapszolgáltatás ingyenes |

A Git a GitHub nélkül is teljes értékű: commitolhatsz, visszaléphetsz, ágakat nyithatsz úgy is, hogy a projekted soha nem hagyja el a gépedet. A GitHub viszont Git nélkül nem ér semmit: amit tárol, az egy Git-repó. (A GitHub nem az egyetlen ilyen szolgáltatás, de a legismertebb; hasonló például a GitLab.)

<div class="decision">

**Egy hasonlat**: a Git és a GitHub úgy viszonyul egymáshoz, mint a **videókészítés** és a **YouTube**. A videót a saját gépeden vagy telefonodon veszed fel és vágod meg: ehhez nem kell internet, és nem kell fiók. A YouTube az a hely, ahová a kész videót feltöltöd, hogy mások is lássák. Amíg a videó csak a gépeden van, rajtad kívül senki nem látja: ugyanígy a commit is csak a gépeden van, amíg fel nem töltöd. Videót YouTube nélkül is készíthetsz, a YouTube viszont videók nélkül üres. A Git a felvétel és a vágás a gépeden, a GitHub a megosztó oldal.

</div>

Ebből következik, hogy **kétszer kell azonosítanod magad**, két különböző helyen:

- a **Gitnek** megmondod, ki vagy: név és e-mail-cím a commitok mellé (a Git „névjegye”);
- a **GitHubra** bejelentkezel: felhasználónév és jelszó, hogy feltölthess.

A legtöbb elakadás abból származik, hogy a kettő közül az egyik hiányzik vagy valaki másé.

Amint a GitHub is a képbe kerül, a repódnak **két példánya** lesz, és ezek között mozgatod a commitokat:

| fogalom | mit jelent |
|---|---|
| **helyi repó** (local repository) | A repó példánya a gépeden. Ebben dolgozol. |
| **távoli repó** (remote repository) | A repó példánya a GitHubon. |
| **feltöltés** (push) | A helyi commitok elküldése a GitHubra. |
| **letöltés** (pull) | A GitHubon lévő újabb commitok lehozása a gépedre. |
| **klónozás** (clone) | Egy GitHubon lévő repó teljes lemásolása egy gépre, ahol még nincs meg. |

A munkád menete így három lépés:

```text
dolgozol a fájlokon  →  commit (mentés a helyi repóba)  →  push (feltöltés a GitHubra)
```

<div class="trap">

**Tipikus hiba**: „Commitoltam, mégsincs fent.” A commit csak a gépeden ment. Amíg nincs push, a GitHubon semmi nem változik, és az oktatód a régi állapotot látja.

</div>

<div class="trap">

**Tipikus hiba**: a projekted mappáját becsomagolod egy zipbe, és a böngészőben húzod be a GitHubon létrehozott üres repóba (**Add file → Upload files**). Ez nem verziókezelés, csak fájlfeltöltés. A zip a Git számára egyetlen átláthatatlan fájl: a repóban nem látszik a kódod, nincs előtörténete, nem lehet soronként megnézni, mi változott, és a gépeden lévő projekt nincs összekötve a repóval, tehát a következő módosításodat sem tudod feltölteni. Ugyanez a baj, ha a fájlokat egyenként húzod be a böngészőbe. A repóba a munkád mindig a **gépedről, a Gittel** kerül fel: commit, utána push, ahogy a következő fejezetek mutatják.

</div>

## 2.2. GitHub-fiók létrehozása

Ha már van GitHub-fiókod, és be tudsz lépni, folytasd a 2.3. résznél.

1. Nyisd meg a böngészőben: <https://github.com/>, és kattints a **Sign up** gombra.
2. ① **Email**: add meg az e-mail-címedet. Olyan címet válassz, amelyet évek múlva is elérsz: a fiókod a szakmai névjegyed lesz, és a jelszó-visszaállítás is erre a címre megy. Az iskolai e-mail-cím a tanulmányaid végén megszűnhet.
3. ② **Password**: adj meg egy jelszót (legalább 8 karakter, legyen benne szám és kisbetű). ③ **Username**: a felhasználóneved.
4. ④ **Your Country/Region**: válaszd ki az országot. Az *Email preferences* négyzetet nem kell bejelölnöd (az a GitHub hírleveleire vonatkozik).
5. Kattints a ⑤ **Create account** gombra. Oldd meg az ellenőrző feladványt, majd írd be azt a **kódot**, amelyet a GitHub az e-mail-címedre küldött.

<p class="figure"><img src="img/common/01-signup.png" style="width: 46%" alt="A GitHub regisztrációs űrlapja, a mezők számozva"></p>

<div class="decision">

**Milyen legyen a felhasználóneved?** Ez benne lesz minden repód címében (`https://github.com/<felhasználónév>/<repónév>`), és az oktatód, később pedig a leendő munkáltatód is látja. Legyen felismerhető és vállalható: a neved valamilyen formája a legjobb választás. Betűket, számokat és kötőjelet tartalmazhat.

</div>

<div class="trap">

**Tipikus hiba**: a jelszót csak az iskolai gép böngészője „tudja”. Jegyezd fel magadnak, vagy használj jelszókezelőt: az első otthoni vagy vizsgán történő bejelentkezésnél szükséged lesz rá.

</div>

## 2.3. Publikus vagy privát?

Minden repónak van **láthatósága** (visibility):

| | ki látja? | mikor válaszd? |
|---|---|---|
| **Public** (publikus) | bárki, bejelentkezés nélkül is | ha az oktatód publikus repót kér, vagy meg akarod mutatni a munkádat |
| **Private** (privát) | csak te, és akit közreműködőként felveszel | ha az oktatód privát repót kér (például dolgozatnál, hogy más ne lássa a megoldásodat) |

Mindig azt válaszd, amit az oktatód kér. A láthatóság később is megváltoztatható (7.3. rész).

<div class="trap">

**Tipikus hiba**: privát repó linkjét küldöd el úgy, hogy az oktatódat nem vetted fel közreműködőnek. Ő a linkre kattintva egy 404-es hibaoldalt lát, mintha a repó nem is létezne.

</div>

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

# 4. fejezet: ugyanez parancssorból, a VS Code termináljában

| | |
|---|---|
| **Témakör** | A Git parancsai a VS Code beépített termináljában: névjegy, helyi repó, feltöltés, letöltés, klónozás |
| **Előfeltétel** | GitHub-fiók (2. fejezet); Visual Studio Code és Git (3.0. rész); egy mappa a munkáddal (a példában egy Python-program) |
| **Időigény** | első alkalommal 30–45 perc |

Amit a 3. fejezetben gombokkal csináltál, azt itt parancsokkal végzed el. A kettő **ugyanazt a repót** kezeli: amit parancssorból commitolsz, azt a Source Control nézet is látja, és fordítva. Hogy miért érdemes ezt is megtanulnod:

- a parancsok minden gépen, minden fejlesztőkörnyezetben és minden operációs rendszeren ugyanazok;
- a Git a parancssorban **megmondja, mi a baj**, és többnyire azt is, mit írj be a javításhoz;
- ha a VS Code gombjai elakadnak, a parancssor akkor is működik.

Ebben a fejezetben a `PS …>` kezdetű sor végére írt szöveg a parancs, amelyet neked kell begépelned (a `PS …>` részt nem), alatta pedig az áll, amit a Git válaszol. A példában egy új mappával dolgozunk (`flower-shop-cli`), hogy a 3. fejezet repóját ne zavarja.

## 4.1. A terminál megnyitása

1. Nyisd meg a mappát a VS Code-ban: **File → Open Folder…**
2. Válaszd a **Terminal → New Terminal** menüpontot (magyar billentyűzeten: **Ctrl+Shift+Ö**). Az ablak alján megnyílik a terminál; Windowson ez PowerShell.
3. Nézd meg a prompt (a villogó kurzor előtti szöveg) útvonalát: abban a mappában kell állnod, amelyet megnyitottál.

<p class="figure"><img src="img/vscode/19-terminal.png" style="width: 95%" alt="A VS Code terminálja: a promptban a megnyitott mappa útvonala, alatta a git --version parancs és a kiírt verziószám"></p>

A képen a 3. fejezet `flower-shop` mappája van megnyitva: a prompt mindig annak a mappának az útvonalát mutatja, amelyben éppen állsz.

Ellenőrizd, hogy jó helyen vagy-e, és hogy a Git telepítve van-e:

```text
PS …\flower-shop-cli> dir
PS …\flower-shop-cli> git --version
```

A `dir` kilistázza a mappa tartalmát: látnod kell benne a programfájljaidat. A `git --version` a Git verziószámát írja ki (például `git version 2.47.0.windows.2`). Ha ehelyett azt kapod, hogy a `git` nem ismerhető fel parancsként, a Git nincs telepítve: 3.0. rész.

<div class="trap">

**Tipikus hiba**: rossz mappában adod ki a parancsokat (például eggyel feljebb, vagy a felhasználói mappádban). A `git init` ott hoz létre repót, ahol éppen állsz. Ha a mappát a **File → Open Folder…** menüvel nyitottad meg, és utána nyitottál terminált, jó helyen vagy. Mappát váltani a `cd` paranccsal tudsz: `cd ..` eggyel feljebb lép, `cd flower-shop-cli` belép a megadott mappába.

</div>

## 4.2. A Git „névjegye”

Ugyanaz a beállítás, mint a 3.2. részben. Először nézd meg, be van-e már állítva:

```text
PS …\flower-shop-cli> git config --global --list
user.name=Teszt Elek
user.email=teszt.elek@email.com
```

Ha a két sor ott van a saját adataiddal, nincs teendőd. Ha hiányzik (vagy a Git ezt írja ki: `fatal: unable to read config file …`, mert még soha semmi nem volt beállítva), add meg:

```text
PS …\flower-shop-cli> git config --global user.name "Teszt Elek"
PS …\flower-shop-cli> git config --global user.email "teszt.elek@email.com"
```

A névnek és a címnek idézőjelben kell állnia. Egyetlen érték lekérdezése: `git config user.name`.

Ha a névjegy hiányzik, az első commit ezzel az üzenettel áll meg:

```text
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.
```

A Git itt pontosan megmondja, mit vár: a két parancsot, a saját adataiddal.

<div class="decision">

**Mit jelent a `--global`?** Azt, hogy a beállítás a gép **minden** repójára érvényes, amelyet ez a Windows-felhasználó használ: egyszer kell megadnod, nem repónként.

</div>

## 4.3. Helyi repó létrehozása és az első commit

Először nézd meg, van-e már repó a mappában:

```text
PS …\flower-shop-cli> git status
fatal: not a git repository (or any of the parent directories): .git
```

Ez az üzenet azt jelenti, hogy itt még nincs repó (ha a 3. fejezet szerint már létrehoztad, akkor a `git status` a repó állapotát írja ki: ugorj a 4.6. részre). Hozd létre:

```text
PS …\flower-shop-cli> git init
Initialized empty Git repository in …/flower-shop-cli/.git/
```

A Git létrehozott egy rejtett `.git` mappát: ebben tárolja a repó teljes előtörténetét. Ehhez a mappához soha ne nyúlj kézzel.

A `git status` a leggyakoribb parancsod: semmit nem változtat, csak megmutatja, hol tartasz. Ha elbizonytalanodsz, ezt add ki.

```text
PS …\flower-shop-cli> git status
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        __pycache__/
        data/
        main.py

nothing added to commit but untracked files present (use "git add" to track)
```

Az *Untracked files* azt jelenti: a Git látja ezeket, de még nem követi. A listában ott a `__pycache__` is, pedig azt nem akarjuk feltölteni. Mielőtt bármit commitolnál, kell egy **`.gitignore`**: hozd létre a fájlt a VS Code-ban (3.3. rész, 2. lépés) ezzel a két sorral:

```text
__pycache__/
.venv/
```

A `git status` most már a `.gitignore` fájlt mutatja, a `__pycache__` mappát nem:

```text
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore
        data/
        main.py
```

Jelöld ki, mi kerüljön a commitba. A pont azt jelenti: minden, ami ebben a mappában változott.

```text
PS …\flower-shop-cli> git add .
```

A parancs nem ír ki semmit; a `git status` mutatja az eredményt (*Changes to be committed*). Végül a commit, üzenettel:

```text
PS …\flower-shop-cli> git commit -m "Első változat"
[master (root-commit) b1cddad] Első változat
 3 files changed, 5 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 data/flowers.txt
 create mode 100644 main.py
```

A `-m` után idézőjelben áll az üzenet. A szögletes zárójelben az ág neve és a commit rövid azonosítója látszik (nálad más betűk és számok lesznek).

<div class="trap">

**Tipikus hiba**: lemarad a `-m "…"`. Ilyenkor a Git egy szövegszerkesztőt nyit meg, és ott várja az üzenetet. Ha ebbe belekerültél: zárd be a megnyílt szerkesztőt mentés nélkül, és add ki újra a parancsot a `-m` kapcsolóval. Ha a szerkesztő a Vim (a terminálban marad, és nem reagál a megszokott módon), nyomd meg az **Esc** billentyűt, írd be: `:q!`, majd nyomj **Enter**t. A commit ilyenkor nem készül el (*Aborting commit due to empty commit message.*), a kijelölt fájlok megmaradnak.

</div>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `git status` a commit után. | `nothing to commit, working tree clean` |
| `git log --oneline` | Egy sor: az azonosító és az `Első változat` üzenet. |

## 4.4. Üres repó létrehozása a GitHubon

A parancssorból a GitHubon nem tudsz repót létrehozni: azt a weboldalon kell.

1. A GitHubon kattints jobb felül a **+** jelre, és válaszd a **New repository** pontot.
2. ① **Repository name**: a repó neve (ékezet és szóköz nélkül), például `flower-shop-cli`. Ha a név szabad, a mező alatt zöld felirat jelzi.
3. ② **Choose visibility**: a listából válaszd ki a láthatóságot: **Public** vagy **Private**.
4. ③ Az alatta lévő három beállításhoz **ne nyúlj**: az *Add README* kapcsoló maradjon **Off**, az *Add .gitignore* listában **No .gitignore**, az *Add license* listában **No license** álljon. A repónak **üresnek** kell lennie, mert a tartalmát a gépedről töltöd fel.
5. Kattints a ④ **Create repository** gombra.

<p class="figure"><img src="img/common/08-new-repository.png" style="width: 66%" alt="A New repository űrlap kitöltve, a mezők számozva"></p>

A képen egy `BookShopCLI` nevű repó látszik; a tiédben a saját repód neve áll.

A GitHub ekkor egy segédoldalt mutat az üres repóról (*Quick setup*). A **…or push an existing repository from the command line** rész alatt három parancs áll, a te repód címével: ezekre lesz szükséged.

<p class="figure"><img src="img/common/09-quick-setup.png" style="width: 95%" alt="Az üres repó segédoldala a három paranccsal"></p>

<div class="trap">

**Tipikus hiba**: bekapcsolod az *Add README* kapcsolót. Ettől a GitHubon lévő repóban lesz egy commit, ami a gépeden nincs meg, és az első push elakad (*rejected*). Ha így jártál, a legegyszerűbb, ha a GitHubon törlöd a repót (Settings → Danger Zone → Delete this repository), és létrehozod újra, üresen.

</div>

## 4.5. Összekötés és az első feltöltés

```text
PS …\flower-shop-cli> git remote add origin https://github.com/<felhasználónév>/flower-shop-cli.git
PS …\flower-shop-cli> git branch -M main
PS …\flower-shop-cli> git push -u origin main
```

- `git remote add origin <cím>`: megmondja a helyi repónak, hol van a távoli párja. Az `origin` a távoli repó szokásos neve.
- `git branch -M main`: az ágat `main` névre nevezi át (a `git init` régebbi beállítás szerint `master` néven hozza létre, a GitHub `main` nevet vár).
- `git push -u origin main`: feltölti a `main` ágat. A `-u` megjegyzi az összerendelést: ezután elég annyit írni, hogy `git push`.

### A bejelentkező ablak

Az első `git push` közben felugrik egy **Connect to GitHub** című ablak: ez a Git saját bejelentkező ablaka (Git Credential Manager). Ha ezen a gépen már bejelentkeztél vele, nem jön elő.

<p class="figure"><img src="img/common/11-connect-to-github.png" style="width: 42%" alt="A Connect to GitHub ablak: Sign in with your browser és Sign in with a code gomb"></p>

1. Válaszd a **Sign in with your browser** gombot.
2. A böngészőben a GitHub megkérdezi, engedélyezed-e a hozzáférést: kattints a zöld **Authorize** gombra. Előtte itt is nézd meg a jobb felső sarokban, kinek a fiókja van belépve.
3. A böngésző kiírja, hogy a hitelesítés sikerült; ezt a lapot bezárhatod. A terminálban a feltöltés magától folytatódik, és így ér véget:

```text
To https://github.com/<felhasználónév>/flower-shop-cli.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

Az utolsó két sor a lényeg: létrejött a `main` ág a GitHubon, és a helyi ág mostantól azt követi.

<div class="decision">

**Két külön bejelentkezés van a gépen.** A VS Code-ba bejelentkezett fiók (3.1. rész) arra kell, hogy a VS Code repót hozhasson létre a GitHubon, és kilistázhassa a repóidat. Magát a feltöltést és a letöltést viszont mindig a Git végzi, akár gombbal, akár parancsból indítod: ő azt a fiókot használja, amelyet a Git bejelentkező ablaka jegyzett meg a Windowsban. Ezért fordulhat elő, hogy a VS Code-ban már be vagy lépve, a feltöltésnél mégis be kell még egyszer jelentkezned.

</div>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `git remote -v` | Két sor az `origin` névvel és a repód címével (fetch, push). |
| `git status` | `Your branch is up to date with 'origin/main'.` és `nothing to commit, working tree clean` |
| Frissíted a repó oldalát a böngészőben. | A segédoldal helyén a fájllista látszik: `.gitignore`, `main.py`, a `data` mappa. |

Ha a repó **privát**, most vedd fel az oktatódat közreműködőnek: 7.2. rész.

## 4.6. A napi menet: status, add, commit, push

```text
PS …\flower-shop-cli> git status
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   main.py

no changes added to commit (use "git add" and/or "git commit -a")
PS …\flower-shop-cli> git add .
PS …\flower-shop-cli> git commit -m "Új sor a főprogramban"
[main e3eb4c7] Új sor a főprogramban
 1 file changed, 1 insertion(+)
PS …\flower-shop-cli> git push
```

Négy parancs, mindig ebben a sorrendben: `status` (mi változott?), `add` (mi megy bele?), `commit` (mentett állapot üzenettel), `push` (fel a GitHubra).

Az új mappát és fájlt (`data`, `docs`) ugyanez a négy parancs viszi fel. Az üres mappát a Git itt sem tárolja (3.6. rész).

A commitok listáját a `git log --oneline` mutatja, a legújabb van felül:

```text
PS …\flower-shop-cli> git log --oneline
e3eb4c7 Új sor a főprogramban
b1cddad Első változat
```

<div class="trap">

**Tipikus hiba**: a `git log` után „beragad” a terminál: a lista alatt **(END)** vagy egy kettőspont áll, és hiába gépelsz, a prompt nem jön vissza. Nem fagyott le semmi: a Git a hosszabb listákat (egyes gépeken a rövideket is) lapozva mutatja, és a lapozóból ki kell lépni. Nyomd meg a **q** betűt. Lapozni a szóközzel és a nyílbillentyűkkel tudsz.

</div>

<p class="figure"><img src="img/vscode/20-git-log-pager.png" style="width: 95%" alt="A git log --oneline kimenete a VS Code termináljában, alatta bekeretezve az END felirat"></p>

A képen a 3. fejezet repójának három commitja látszik, alul a lapozó **(END)** jelzésével.

<div class="trap">

**Tipikus hiba**: a `git commit` után azt hiszed, készen vagy. Nézd meg a `git status` kimenetét: ha azt írja, `Your branch is ahead of 'origin/main' by 1 commit`, akkor a commit még csak a gépeden van. A `git push` viszi fel.

</div>

## 4.7. Letöltés és klónozás

**Meglévő repó frissítése** (a másik gépről feltöltött változások lehozása) a munka elején:

```text
PS …\flower-shop-cli> git pull
```

**Klónozás** olyan gépre, ahol a repó még nincs meg. Lépj abba a mappába, ahová tenni szeretnéd (például `cd C:\Munka`), és add ki:

```text
PS C:\Munka> git clone https://github.com/<felhasználónév>/flower-shop-cli.git
Cloning into 'flower-shop-cli'...
```

A `clone` létrehozza a `flower-shop-cli` mappát a repó teljes tartalmával. Ezt a mappát nyisd meg a VS Code-ban (**File → Open Folder…**). A címet a repó főoldalán a zöld **Code** gomb alatt találod (**HTTPS**).

## 4.8. Ha a `__pycache__` már felkerült

A `.gitignore` csak azokra a fájlokra hat, amelyeket a Git még nem követ. Ha a `__pycache__` mappa egy korábbi commitban már bekerült a repóba, így veheted ki úgy, hogy a gépeden megmarad:

```text
PS …\flower-shop-cli> git rm -r --cached __pycache__
PS …\flower-shop-cli> git add .gitignore
PS …\flower-shop-cli> git commit -m "A __pycache__ kivétele a repóból"
PS …\flower-shop-cli> git push
```

Előtte a `.gitignore` fájlban legyen ott a `__pycache__/` sor, különben a következő `git add .` visszateszi.

## 4.9. Hibaüzenetek

A Git hibaüzenetei hosszúak, de az első sor mindig megmondja a lényeget. Olvasd el, mielőtt bármit újra próbálsz.

| Mit ír ki a Git? | Mit jelent? | Mit tegyél? |
|---|---|---|
| `fatal: not a git repository (or any of the parent directories): .git` | Abban a mappában, ahol állsz, nincs repó. | Rossz mappában vagy (`cd`), vagy még nem volt `git init`. |
| `Author identity unknown` … `Please tell me who you are.` | Hiányzik a Git névjegye. | 4.2. rész: a két `git config` parancs, majd újra commit. |
| `nothing to commit, working tree clean` | Nincs mit commitolni: nem változott semmi a legutóbbi commit óta. | Ha dolgoztál, nem mentetted el a fájlokat (**Ctrl+S**). |
| `error: remote origin already exists.` | A távoli cím már be van állítva. | Nem kell újra megadni. A jelenlegit a `git remote -v` mutatja; rossz címet a `git remote set-url origin <cím>` javít. |
| `error: src refspec main does not match any` | Nincs `main` nevű ágad (még `master` a neve), vagy még egyetlen commit sincs. | `git branch -M main`; ha nincs commit: `git add .` és `git commit -m "…"`, majd újra push. |
| `fatal: No configured push destination.` | A helyi repó nem tudja, hová töltsön fel. | 4.5. rész: `git remote add origin <cím>`, majd `git push -u origin main`. |
| `fatal: The current branch main has no upstream branch.` | A távoli cím megvan, de a `main` ágat még nem töltötted fel, ezért a Git nem tudja, hová tartozik. | `git push -u origin main` (4.5. rész); utána már elég a `git push`. |
| `! [rejected] main -> main (fetch first)` … `Updates were rejected because the remote contains work that you do not have locally.` | A GitHubon van olyan commit, ami nálad nincs (másik gépről töltötted fel, vagy a weben hoztad létre). | `git pull`, utána `git push`. Ha szövegszerkesztő nyílik meg, az összefésülés üzenetét kéri: a kilépést a 8.8. rész mutatja meg. Ha ez az **első** feltöltés, a GitHubon nem üres a repó: 4.4. rész, „Tipikus hiba”. |
| `fatal: Need to specify how to reconcile divergent branches.` | A `git pull` nem tudja, hogyan fésülje össze a két gépen készült commitokat. | `git pull --no-rebase --no-edit`, utána `git push`. (A `--no-edit` miatt nem nyílik meg szövegszerkesztő.) |
| `fatal: User cancelled dialog.`, utána a terminál ezt kérdezi: `Username for 'https://github.com':` | Bezártad a *Connect to GitHub* ablakot, a Git ezért a terminálban kérné a nevet és a jelszót (jelszóval a GitHub nem enged feltölteni). | **Ctrl + C**, majd add ki újra a `git push` parancsot, és az ablakban jelentkezz be a böngészővel. |
| `remote: Repository not found.` | Rossz a cím, vagy privát a repó, és nem azzal a fiókkal vagy belépve, amelyik látja. | Ellenőrizd a címet (`git remote -v`) és a Hitelesítőadat-kezelőt (7.4. rész). |
| `remote: Permission to … denied to …` (403) | A gépen más GitHub-fiók jelszava van eltárolva. | Hitelesítőadat-kezelő: a `git:https://github.com` bejegyzés eltávolítása (7.4. rész), majd újra `git push`. |
| A lista alatt `(END)` vagy `:` áll, és a terminál nem fogad parancsot. | Nyitva van a Git lapozója (például `git log` után). | Nyomd meg a **q** betűt. |
| A `git status` listájában ilyen név áll: `"\303\241rv\303\255z.txt"` | Nem hiba: ékezetes fájlnév (itt: `árvíz.txt`). A Git az ékezetes betűket kódszámokkal írja ki. | Nincs teendőd; a GitHubon a név helyesen látszik. Egyszerűbb, ha a fájlok nevében nem használsz ékezetet. |
| `warning: in the working copy of '…', LF will be replaced by CRLF the next time Git touches it` | Nem hiba: a Git egységesíti a sorvégeket a Windows és a többi rendszer között. | Nincs teendőd. |

<div class="trap">

**Tipikus hiba**: a `rejected` üzenetre a `git push --force` a válasz, mert „valaki azt mondta, az megoldja”. A `--force` felülírja a GitHubon lévő változatot a tiéddel: ami ott volt és nálad nincs meg, elvész. A megoldás a `git pull`.

</div>

## 4.10. Parancsok egy helyen

| mikor? | parancs |
|---|---|
| **egyszer, gépenként** | `git config --global user.name "Név"` |
| | `git config --global user.email "cím"` |
| **egyszer, projektenként** | `git init` |
| | a `.gitignore` létrehozása (`__pycache__/`, `.venv/`) |
| | `git add .` |
| | `git commit -m "Első változat"` |
| | `git remote add origin https://github.com/<felhasználónév>/<repónév>.git` |
| | `git branch -M main` |
| | `git push -u origin main` |
| **minden munkamenet elején** | `git pull` |
| **minden munkamenet végén** | `git status` |
| | `git add .` |
| | `git commit -m "Mi változott"` |
| | `git push` |
| **ha elbizonytalanodsz** | `git status`, `git log --oneline`, `git remote -v` |
| **új gépen** | `git clone https://github.com/<felhasználónév>/<repónév>.git` |

# 5. fejezet: GitHub a Visual Studio felületéről

| | |
|---|---|
| **Témakör** | Bejelentkezés, repó létrehozása, feltöltés, mappák, otthoni folytatás a Visual Studio 2026 menüiből |
| **Előfeltétel** | GitHub-fiók (2. fejezet); Visual Studio 2026; egy megnyitott projekt |
| **Időigény** | első alkalommal 20–30 perc, utána egy feltöltés fél perc |

Ebben a fejezetben mindent a Visual Studio ablakaiból végzünk, parancsok nélkül. A példaprojekt egy `FlowerShopCLI` nevű konzolos alkalmazás, de a lépések ugyanazok Windows Forms- és ASP.NET-projektnél is.

## A kiinduló projekt

Az útmutató abból indul ki, hogy a projekt létrehozásakor a **Place solution and project in the same directory** lehetőség **be van jelölve**. Így a solution fájlja (`.slnx`) és a projekt fájljai (`.csproj`, `Program.cs`) **egy mappában** vannak, és ez a mappa lesz a repó gyökere:

```text
FlowerShopCLI\
├── FlowerShopCLI.csproj
├── FlowerShopCLI.slnx
└── Program.cs
```

<p class="figure"><img src="img/vs/01-configure-new-project.png" style="width: 62%" alt="A Configure your new project ablak a bejelölt Place solution and project in the same directory négyzettel"></p>

A képen egy `BookShopCLI` nevű projekt létrehozása látszik (ez lesz a 6. fejezet példája). A lényeg a bejelölt négyzet, és alatta a sor, amely megmutatja, melyik mappában jön létre a projekt.

Ha nálad a kettő külön mappában van, az sem baj: minden lépés ugyanúgy működik, csak a mappák eggyel mélyebben lesznek (lásd az 5.6. rész végén a „Jó tudni” dobozt).

## 5.1. Bejelentkezés a GitHub-fiókoddal

A Visual Studiónak tudnia kell, kinek a nevében tölt fel a GitHubra.

1. Válaszd a **File → Account Settings…** menüpontot. (Ugyanide jutsz, ha a Visual Studio jobb felső sarkában a fiókikonra kattintasz, és az **Account settings** pontot választod.)
2. Az **All Accounts** résznél kattints a **+ Add** gombra, és a lenyíló listából válaszd a **GitHub** lehetőséget.
3. Megnyílik a **böngésző**. Ha ott még nem vagy belépve a GitHubra, most kéri a felhasználónevedet és a jelszavadat. Ha már be vagy lépve, az **Authorize Visual Studio** oldal először megkérdezi, melyik fiókkal folytatod: kattints a **Continue** gombra.
4. A következő oldal felsorolja, mihez kér hozzáférést a Visual Studio. Görgess az oldal aljára, és kattints a zöld **Authorize github** gombra.
5. A böngésző kiírja, hogy visszairányít az alkalmazáshoz (*You are being redirected to the authorized application*). Ha megkérdezi, megnyithatja-e a hivatkozást a Visual Studióval, engedd meg. Térj vissza a Visual Studióba: az **All Accounts** listában megjelent a GitHub-fiókod.

<p class="figure"><img src="img/vs/02-account-settings-add.png" style="width: 80%" alt="Az Account Settings ablak: az Add gomb lenyitott listája a GitHub ponttal"></p>

<p class="figure"><img src="img/vs/03-authorize-visual-studio.png" style="width: 46%" alt="Az Authorize Visual Studio oldal alja a zöld Authorize github gombbal"></p>

<div class="decision">

**Jó tudni**: ha ezt a lépést kihagytad, nem kell visszajönnöd ide. A repó létrehozásakor (5.3. rész) az **Account** mező listájából is elindíthatod a bejelentkezést: **Sign in… → GitHub**.

</div>

<div class="trap">

**Tipikus hiba**: a Visual Studio **Microsoft-fiókja** és a **GitHub-fiók** két külön dolog. Attól, hogy a Visual Studióba be vagy jelentkezve (például az iskolai Microsoft-fiókkal), a GitHubra még nem tudsz feltölteni. A listában külön sorban, GitHub-ikonnal kell szerepelnie a GitHub-fiókodnak.

</div>

<div class="trap">

**Tipikus hiba**: a listában **valaki más** GitHub-fiókja áll. Távolítsd el (a fiók sorának végén a **…** gomb, majd **Remove account**), mielőtt a sajátodat hozzáadod, különben a repód az ő neve alatt jöhet létre.

</div>

## 5.2. A Git „névjegye”: név és e-mail-cím

Minden commit mellé odakerül, **ki** készítette: egy név és egy e-mail-cím. Ezt a Git a gép beállításaiból veszi, nem a GitHub-fiókodból.

Ha a névjegy hiányzik, a Visual Studio ettől még létrehozza a repót és az első commitokat, csak éppen a **Windows-felhasználóneveddel** írja alá őket. A GitHubon az ilyen commit nem kapcsolódik a fiókodhoz: szürke, névtelen szerzőként jelenik meg. Ezért a névjegyet az első commit **előtt** érdemes ellenőrizni.

1. Válaszd a **Git → Settings** menüpontot. A szerkesztő helyén megnyílik egy **Options** fül.
2. A bal oldali fában ezt keresd: **Source Control → Git Settings → Git Global Config**.
3. Nézd meg a **User name** és az **Email** mezőt. Ha üres, vagy nem a te adataid állnak ott, írd be a nevedet és az e-mail-címedet.
4. Külön mentés gomb nincs: amint kikattintasz a mezőből (vagy a **Tab** billentyűvel továbblépsz), a beállítás elmentődik. Az *Options* fület utána bezárhatod.

<p class="figure"><img src="img/vs/04-git-global-config.png" style="width: 90%" alt="Az Options fül Git Global Config lapja a User name és az Email mezővel"></p>

<div class="decision">

**Milyen e-mail-címet adj meg?** Azt, amellyel a GitHubra regisztráltál: a GitHub ebből ismeri fel, hogy a commit a tiéd, és így jelenik meg mellette a profilképed. Ez a cím a commitokkal együtt publikus repóban bárki számára látható lesz.

</div>

<div class="decision">

**Mi a Default branch name?** Az ág (*branch*) a commitok sora; egy új repóban egyetlen ág van. Ha ezt a mezőt üresen hagyod, az ág neve `master` lesz (az útmutató képein is ezt látod). A GitHub a saját felületén létrehozott repókban `main` nevet ad neki. A kettő között csak a név a különbség; ha azt szeretnéd, hogy nálad is `main` legyen, írd be a mezőbe: `main`.

</div>

## 5.3. Repó létrehozása a projektből és az első feltöltés

Nyisd meg azt a projektet, amelyet fel szeretnél tölteni. Egy projektből **egyszer** kell repót létrehozni; utána már csak a változásokat töltöd fel (5.5. rész).

Amíg a projektnek nincs repója, a **Git Changes** ablak (**View → Git Changes**) ezt írja: *Git version control isn't being used yet.*

<p class="figure"><img src="img/vs/05-git-changes-no-repo.png" style="width: 36%" alt="A Git Changes ablak repó nélküli projektnél, a Create Git Repository gombbal"></p>

1. Válaszd a **Git → Create Git Repository…** menüpontot (vagy kattints a Git Changes ablak **Create Git Repository…** gombjára).
2. A bal oldalon, a **Push to a new remote** alatt a **GitHub** legyen kiválasztva.
3. Töltsd ki az ablakot:

| mező | mit írj be? |
|---|---|
| ① **Local path** | Ne írd át: ez a projekt mappája, ez lesz a repó gyökere. |
| ② **.gitignore template** | Maradjon az alapértelmezett: *Default (VisualStudio)*. Ettől nem kerül fel a `bin` és az `obj` mappa. |
| ③ **Account** | A GitHub-fiókod. Ha üres: nyisd le, **Sign in… → GitHub** (5.1. rész). Ha nem a tiéd áll itt, ne menj tovább. |
| ④ **Repository name** | A repó neve a GitHubon. Alapból a solution neve; ha az oktatód más nevet kért, azt írd be. Ékezet és szóköz ne legyen benne. |
| ⑤ **Visibility** | **Private** vagy **Public**: amit az oktatód kért. Az alapértelmezés a *Private*. |

A *License template*, az *Add a README.md* és a *Description* mezőhöz nem kell nyúlnod; az *Owner* a felhasználóneved.

4. Kattints a ⑥ **Create and Push** gombra.

<p class="figure"><img src="img/vs/06-create-git-repository.png" style="width: 76%" alt="A Create a Git repository ablak kitöltve, a mezők számozva"></p>

A Visual Studio ekkor egyszerre több dolgot végez el: létrehozza a helyi repót a projekt mappájában, elkészíti a `.gitignore` és a `.gitattributes` fájlt, megcsinálja az első commitokat, és feltölti őket a GitHubra az új repóba. Közben a bal alsó sarokban a *Create GitHub repository started* értesítés látszik; néhány másodperc múlva a Git Changes ablakban megjelenik az ág neve (`master`).

<div class="trap">

**Tipikus hiba**: a *Visibility* mezőt nem nézed meg, és a repó privát marad, pedig publikusat kértek. Az oktatód ilyenkor 404-es hibát lát a linkeden. Javítás: 7.3. rész.

</div>

<div class="trap">

**Tipikus hiba**: „a repó már létezik”. A GitHubon egy fiókon belül nem lehet két azonos nevű repó. Ha korábban már létrehoztál ilyen nevűt (például egy félbehagyott próbálkozásnál), válassz más nevet, vagy töröld a régit a GitHubon.

</div>

## 5.4. Ellenőrzés a böngészőben

Soha ne hidd el látatlanban, hogy a munkád fent van: nézd meg.

1. Nyisd meg a böngészőben: `https://github.com/<felhasználónév>/<repónév>`. Gyorsabb út: a GitHubon a jobb felső sarokban a profilképed → **Your repositories**, és ott a repó neve.
2. Nézd végig az alábbi táblát.

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnézed a repó neve melletti feliratot. | `Public` vagy `Private`, ahogy kérték. |
| Megnézed a fájllistát. | Ott a `.gitattributes`, a `.gitignore`, a solution fájlja (`.slnx` vagy `.sln`), a `.csproj` és a `Program.cs` (vagy a `Form1.cs`, a kontrollerek). **Nincs** `bin` és `obj` mappa. |
| Megnyitod a `Program.cs` fájlt. | Az a kód áll benne, amit a gépeden is látsz. |

<p class="figure"><img src="img/vs/07-repo-after-create.png" style="width: 85%" alt="A frissen létrehozott privát repó főoldala a GitHubon a fájllistával"></p>

Ha a repó **privát**, most vedd fel az oktatódat közreműködőnek: 7.2. rész. A repó főoldaláról és a link elküldéséről a 7.1. rész szól.

## 5.5. Módosítás utáni feltöltés: Commit All and Push

Innentől ez a napi rutin. Dolgozol a projekten, és amikor egy rész elkészült (legkésőbb az óra vagy a dolgozat végén), feltöltöd.

1. **Ments el mindent:** **File → Save All** (**Ctrl + Shift + S**). Amit nem mentettél el, az nem kerül be a commitba.
2. Nyisd meg a **Git Changes** ablakot: **View → Git Changes**.
3. A ① **Changes** listában látod a megváltozott fájlokat. A fájlnév melletti betű jelzi, mi történt vele: **A** = új fájl (added), **M** = módosult (modified), **D** = törölted (deleted).
4. A ② szövegmezőbe írj egy rövid **üzenetet** arról, mit csináltál (például: `3. feladat kész`). Üzenet nélkül nem lehet commitolni.
5. A **Commit All** gomb jobb szélén kattints a ③ kis **nyílra**, és válaszd a ④ **Commit All and Push** lehetőséget.

<p class="figure"><img src="img/vs/08-git-changes-commit-menu.png" style="width: 78%" alt="A Git Changes ablak: Changes lista, üzenetmező és a Commit All gomb lenyitott menüje"></p>

Ha minden rendben, az ablak tetején kék sáv jelenik meg: *Successfully pushed to origin/master.* A *Changes* lista kiürül.

<p class="figure"><img src="img/vs/09-pushed-infobar.png" style="width: 36%" alt="A Git Changes ablak a sikeres feltöltés után"></p>

<div class="trap">

**Tipikus hiba**: a **Commit All** gombra kattintasz a nyíl helyett. Ilyenkor csak a commit készül el a gépeden, a feltöltés nem. Felismered róla, hogy a Git Changes ablakban az ág neve alatt álló számpár első tagja már nem 0 (például `1 / 0`): ennyi commit vár feltöltésre. Kattints az ág neve melletti **felfelé mutató nyílra** (**Push**), és a commitok felmennek.

</div>

### Ha a Visual Studio megerősítést kér

A feltöltések környékén a Visual Studio többféle módon megállíthat. Egyik sem hiba: mindegyik azt kérdezi, **ki vagy**. Nézd meg, melyiket látod.

**a) Sárga sáv a Git Changes ablak tetején:** *Configure your user name and email address before committing changes.* Ez a leggyakoribb. Azt jelenti, hogy a gépen **hiányzik a Git névjegye** (5.2. rész): a repó ugyan létrejött, de a Visual Studio nem tudja, kinek a nevével írja alá a commitjaidat.

<p class="figure"><img src="img/vs/10-configure-warning.png" style="width: 36%" alt="A Git Changes ablak tetején a sárga figyelmeztető sáv a Configure hivatkozással"></p>

1. Kattints a sávban a **Configure** hivatkozásra. Megnyílik a **Git User Information** ablak.
2. **Nézd meg, mi áll a mezőkben.** A Visual Studio előre kitölti őket a bejelentkezett Microsoft-fiók nevével és címével, ami nem biztos, hogy az, amit a commitjaid mellett látni szeretnél. Írd be a nevedet és a GitHubnál használt e-mail-címedet.
3. A **Set in global .gitconfig** négyzet maradjon bejelölve (így a gép minden repójára érvényes lesz), és kattints a **Save** gombra. A sárga sáv eltűnik.

<p class="figure"><img src="img/vs/11-git-user-information.png" style="width: 58%" alt="A Git User Information ablak kitöltve"></p>

A sáv megjelenése előtt, a repó létrehozásakor készült commitok szerzője ilyenkor a Windows-felhasználóneved lett. Ezeken utólag nem kell változtatnod; a lényeg, hogy a következő commitok már a te nevedet viseljék.

**b) A böngészőben megnyílik a GitHub engedélykérő oldala.** A Visual Studio azt jelzi, hogy a GitHub-fiókodat újra hitelesíteni kell (például lejárt a bejelentkezés). Járj el úgy, mint az 5.1. részben: **Continue**, majd **Authorize github**.

**c) „Connect to GitHub” ablak** (a Git saját bejelentkező ablaka, **Sign in with your browser** gombbal). Ez akkor jelenik meg, ha a Windows még nem tárolt a géphez GitHub-bejelentkezést. Kattints a **Sign in with your browser** gombra, a böngészőben engedélyezd a hozzáférést, és térj vissza a Visual Studióba. A feltöltés magától folytatódik.

<div class="trap">

**Tipikus hiba**: a felugró ablakot bezárod vagy a **Cancel** gombra kattintasz, mert „csak útban van”. A commit ilyenkor elkészülhet, de a feltöltés elmarad. Ha megszakítottad, a Git Changes ablakban a **Push** (felfelé mutató nyíl) gombbal újra megpróbálhatod: az ablak ismét megjelenik.

</div>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A feltöltés után megnézed a Git Changes ablakot. | A *Changes* alatt ez áll: *There are no unstaged changes in the working directory.* Az ág neve alatt `0 / 0`. |
| Frissíted a repó főoldalát a böngészőben (**F5**). | A fájllista fölött az imént beírt commit-üzenet áll, „now” vagy néhány másodperces idővel, mellette a te neved. |
| Megnyitod a módosított fájlt a GitHubon. | Az új tartalom látszik benne. |

## 5.6. Mappák a repóban: `data` és `docs`

Két mappát érdemes megszoknod:

- **`data`**: a program adatfájljai (például `.csv`, `.txt`). A program innen olvas, és ide ír.
- **`docs`**: a dokumentáció, például a feladatleírás vagy a saját jegyzeteid.

Mindkettő a **projekt mappájába** kerül, a `Program.cs` mellé. Mivel a projekt mappája egyben a repó gyökere (lásd a fejezet elején: A kiinduló projekt), a GitHubon a repó főoldalán fogod látni őket:

```text
FlowerShopCLI\                    ← a projekt mappája = a repó gyökere
├── .gitignore
├── data\
│   └── flowers.csv
├── docs\
│   └── feladat.pdf
├── FlowerShopCLI.csproj
├── FlowerShopCLI.slnx
└── Program.cs
```

<div class="trap">

**A legfontosabb szabály: a Git üres mappát nem tárol.** Ha létrehozol egy `docs` mappát, de nem teszel bele fájlt, a Git Changes ablakban semmi nem jelenik meg, és a GitHubon sem lesz ott. A mappa akkor „létezik” a Git számára, amikor legalább egy fájl van benne.

</div>

### Mappa létrehozása és fájl elhelyezése

1. A **Solution Explorerben** kattints jobb gombbal a **projekt** nevére (nem a legfelső, *Solution* kezdetű sorra!), és válaszd az **Add → New Folder** pontot. A neve legyen `data`. (Jobb klikk nélkül: jelöld ki a projektet, majd **Project → New Folder**.)
2. Tedd bele az adatfájlt: jobb klikk a `data` mappán → **Add → Existing Item…**, a fájltípus-szűrőt állítsd **All Files (\*.\*)** értékre, keresd ki a fájlt, és kattints az **Add** gombra. A Visual Studio a fájlt **bemásolja** a `data` mappába.
3. Ugyanígy hozd létre a `docs` mappát, és tedd bele a dokumentumot (például a feladatleírás PDF-jét).

<p class="figure"><img src="img/vs/12-add-new-folder.png" style="width: 70%" alt="A projekt jobb gombos menüje: Add, New Folder"></p>

<p class="figure"><img src="img/vs/13-solution-explorer-data-docs.png" style="width: 36%" alt="A Solution Explorer a data és a docs mappával"></p>

A Solution Explorerben a fájlok előtti kis jel a Git szerinti állapotukat mutatja: a zöld **+** új, még nem commitolt fájl; a kék lakat azt jelenti, hogy a fájl változatlan a legutóbbi commit óta.

Ha a Visual Studióban nem boldogulsz, a **Fájlkezelőben** is megcsinálhatod: a Solution Explorerben jobb klikk a projekten → **Open in File Explorer**, ott hozd létre a mappát, és másold bele a fájlt. A Solution Explorer a projekt mappájának tartalmát magától megmutatja, a Git pedig a lemezt figyeli: ami a repó mappájában van, azt észreveszi.

Végül töltsd fel a változásokat (5.5. rész: **Commit All and Push**).

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod a Git Changes ablakot a commit előtt. | A *Changes* listában ott van a `data\…` és a `docs\…` fájl, **A** jellel. |
| A feltöltés után megnézed a repót a böngészőben. | A repó főoldalán ott a `data` és a `docs` mappa, mindkettőben a fájl. |

<div class="trap">

**Tipikus hiba**: az adatfájlt a `bin\Debug\net10.0` mappába másolod, mert „onnan fut a program”. A `bin` mappát a `.gitignore` kizárja, így a fájl soha nem kerül fel a GitHubra, és aki letölti a repódat, annál a program nem találja az adatot.

</div>

<div class="trap">

**Tipikus hiba**: a jobb klikk a legfelső, *Solution* kezdetű sorra megy, és az **Add → New Solution Folder** pontot választod. Az csak egy **virtuális** csoport a Visual Studióban: a lemezen nem jön létre mappa, így a Git sem látja, és a GitHubra sem kerül fel.

</div>

<div class="decision">

**Jó tudni: ha a solution és a projekt külön mappában van.** Ha a projekt létrehozásakor nem jelölted be a *Place solution and project in the same directory* lehetőséget, akkor a repó gyökere a solution mappája, a projekt pedig eggyel beljebb, egy azonos nevű almappában van. A `data` mappa ilyenkor is a projektbe kerül (a fenti módon). Ha a `docs` mappát a repó gyökerébe szeretnéd tenni, a Fájlkezelőben hozd létre a solution fájlja (`.slnx`) mellett.

</div>

## 5.7. Mi nem kerül fel, és miért

A repó létrehozásakor a Visual Studio készített egy **`.gitignore`** fájlt. Az ebben felsorolt mappákat és fájlokat a Git nem figyeli:

| nem kerül fel | miért? |
|---|---|
| `bin\`, `obj\` | A fordítás eredménye: a forráskódból bármikor újra előáll, és gépenként más. |
| `.vs\` | A Visual Studio saját beállításai (megnyitott fájlok, ablakelrendezés). |
| `*.user` fájlok | Személyes, gépfüggő beállítások. |

Ez így jó: a repóba a **forrás** való, nem a lefordított program. Aki letölti, annál a Visual Studio az első futtatáskor mindent újra lefordít.

<div class="trap">

**Tipikus hiba**: a repót nem a Visual Studio hozta létre (hanem például a GitHub weboldalán töltötted fel a fájlokat), ezért nincs `.gitignore`, és a `bin`, `obj` mappa is felkerült több száz fájllal. Ha a repó fájllistájában `bin` vagy `obj` mappát látsz, hiányzik a `.gitignore`. A pótlását a 6. fejezet mutatja meg (`dotnet new gitignore`).

</div>

## 5.8. Folytatás másik gépen: klónozás, pull, push

A GitHubon lévő repót bármelyik gépre le tudod hozni (például otthonra), és ott folytathatod.

### Első alkalommal az új gépen: klónozás

1. Jelentkezz be a Visual Studióban a GitHub-fiókoddal (5.1. rész).
2. Válaszd a **Git → Clone Repository…** menüpontot (a kezdőablakban: **Clone a repository**). Ha éppen nyitva van egy másik projekted, a Visual Studio ilyenkor bezárja.
3. A **Browse a repository** alatt kattints a **GitHub** gombra. Megnyílik az **Open from GitHub** ablak, benne a saját repóid listája (a privátak mellett lakat).
4. Kattints a repóra, a **Local path** mezőben nézd meg (vagy a **Browse…** gombbal válaszd ki), hová kerüljön a gépeden, majd kattints a **Clone** gombra.
5. A Visual Studio letölti a repót, és megnyitja a solutiont. Ha a Solution Explorer mappanézetben nyílik meg, kattints duplán a solution fájljára (`.slnx` vagy `.sln`).

<p class="figure"><img src="img/vs/14-open-from-github.png" style="width: 46%" alt="Az Open from GitHub ablak a kiválasztott repóval"></p>

Más repóját (például az oktatódét) a címével klónozhatod: a GitHubon a repó főoldalán zöld **Code** gomb → **Local** fül → **HTTPS** → másold ki a címet, és illeszd be a *Clone a repository* ablak **Repository location** mezőjébe; a **Path** mezőben add meg a helyét, majd **Clone**.

### Minden munkamenet elején: pull

Ha két gépen is dolgozol, a munka **elején** mindig hozd le a másik gépről feltöltött változásokat:

- **Git → Pull**, vagy a Git Changes ablak tetején a **lefelé mutató nyíl**.

### Minden munkamenet végén: commit és push

Ahogy az 5.5. részben: **Commit All and Push**.

```text
munka elején:  Pull           (lehozod, ami a másik gépről felment)
munka végén:   Commit All and Push   (felküldöd, amit most csináltál)
```

<div class="trap">

**Tipikus hiba**: kihagyod a pullt, és a push elakad azzal, hogy a távoli repóban olyan változás van, ami nálad nincs. Ilyenkor előbb **Pull**, utána újra **Push**. Ha ugyanazt a sort mindkét gépen módosítottad, a Visual Studio ütközést (merge conflict) jelez: a feloldását a 8.7. rész mutatja meg. Ha bizonytalan vagy, kérj segítséget az oktatódtól, mielőtt bármit törölnél.

</div>

## 5.9. Kijelentkezés a Visual Studióból (közös gépen)

Erre csak akkor van szükség, ha a gépen ugyanazt a Windows-felhasználót többen használjátok. Ha saját Windows-fiókkal lépsz be, a bejelentkezésed a fiókodban marad, más nem fér hozzá.

1. **File → Account Settings…**
2. Az **All Accounts** listában a GitHub-fiókod sorának végén kattints a **…** gombra, és válaszd a **Remove account** pontot.
3. Végezd el a többi teendőt is: 7.4. rész.

## 5.10. Hibakereső

| Mit látsz? | Mi az oka? | Mit tegyél? |
|---|---|---|
| A **Git** menüben nincs *Create Git Repository*, csak *Fetch*, *Pull*, *Push* stb. | A projekt már Git-repó. | Nem kell újat létrehozni: 5.5. rész. |
| A *Create a Git repository* ablakban nincs fiók az **Account** mezőben. | Nem vagy bejelentkezve a GitHubra a Visual Studióban. | Az *Account* listájában **Sign in… → GitHub** (5.1. rész). |
| Az **Account** mezőben más neve áll. | Más GitHub-fiókja van bejelentkezve a Visual Studióban. | Távolítsd el a fiókját (5.9.), add hozzá a sajátodat (5.1.). |
| Sárga sáv a Git Changes tetején: *Configure your user name and email address…* | Hiányzik a Git névjegye. | **Configure**, a mezők ellenőrzése, **Save** (5.5. rész, a) pont). |
| A GitHubon a commitod mellett nem a neved, hanem egy szürke, ismeretlen szerző áll. | A commit névjegy nélkül készült, a Windows-felhasználóneveddel. | Állítsd be a névjegyet (5.2.); a következő commitok már jók lesznek. |
| A pushnál *Select an account* ablak jelenik meg. | A gépen több GitHub-fiók bejelentkezése van eltárolva. | Válaszd ki a sajátodat, és kattints a **Continue** gombra. |
| A Git Changes ablakban nem változik semmi, pedig dolgoztál. | Nem mentettél, vagy a fájl a repó mappáján kívül van. | **Ctrl + Shift + S**; ellenőrizd, hová mentetted a fájlt. |
| Az új mappa nem jelenik meg a Git Changes ablakban. | Üres, vagy *Solution Folder* lett belőle. | 5.6. rész. |
| A GitHubon nincs ott a legutóbbi munkád. | Csak commit volt, push nem; vagy a push elakadt egy ablaknál. | Git Changes → **Push** (felfelé mutató nyíl); 5.5. rész. |
| A push hibát jelez: a távoli repóban újabb változások vannak. | A másik gépről (vagy a weben) közben feltöltöttél valamit. | **Pull**, utána **Push** (5.8.). |
| 403-as hiba, vagy „permission denied” a pushnál. | Más fiók bejelentkezése van eltárolva a gépen. | Hitelesítőadat-kezelő: a `git:https://github.com` bejegyzés eltávolítása (7.4. rész), majd újra push. |
| A Git Changes azt írja: *Git version control isn't being used yet*, pedig a repót a terminálból már létrehoztad. | A Visual Studio a nyitott solution mellett nem vette észre az új repót. | **File → Close Solution**, majd nyisd meg újra a solutiont. |
| Az oktatód 404-et lát a linkeden. | A repó privát, és ő nem közreműködő (vagy még nem fogadta el a meghívót). | Vedd fel közreműködőnek (7.2. rész), vagy állítsd publikusra (7.3. rész). |
| A GitHubon ott a `bin` és az `obj` mappa. | Nincs `.gitignore`. | 6. fejezet: `dotnet new gitignore`. |

## 5.11. Ellenőrzőlista beadás előtt

- Minden fájlt elmentettem (**Ctrl + Shift + S**).
- A Git Changes ablakban a *Changes* lista üres, és nincs feltöltésre váró commit (az ág neve alatt `0 / 0`).
- A böngészőben megnyitottam a repót, és a fájllista fölött az utolsó commit-üzenetem áll.
- A repóban ott van minden, amit kértek (`data`, `docs`, a forrásfájlok), és nincs benne `bin` vagy `obj`.
- A láthatóság az, amit kértek. Privát repónál az oktatóm szerepel a közreműködők között.
- A **repó** linkjét küldtem el (nem a profilomét), azon a csatornán, amelyet az oktatóm kért.
- Ha közösen használt Windows-felhasználóval dolgoztam, kijelentkeztem (7.4. rész).

# 6. fejezet: ugyanez parancssorból, a Visual Studio termináljában

| | |
|---|---|
| **Témakör** | A Git parancsai a Visual Studio beépített termináljában: névjegy, helyi repó, feltöltés, letöltés, klónozás |
| **Előfeltétel** | GitHub-fiók (2. fejezet); Visual Studio 2026; egy megnyitott projekt |
| **Időigény** | első alkalommal 30 perc |

Amit az 5. fejezetben gombokkal csináltál, azt itt parancsokkal végzed el. A kettő **ugyanazt a repót** kezeli: amit parancssorból commitolsz, azt a Git Changes ablak is látja, és fordítva. Hogy miért érdemes ezt is megtanulnod:

- a parancsok minden gépen, minden fejlesztőkörnyezetben és minden operációs rendszeren ugyanazok;
- a Git a parancssorban **megmondja, mi a baj**, és többnyire azt is, mit írj be a javításhoz;
- ha a Visual Studio ablakai elakadnak, a parancssor akkor is működik.

Ha a Visual Studio Code terminálos fejezetét (4. fejezet) már végigcsináltad, a parancsok ismerősek lesznek: a Git ugyanaz. Ami itt más: a terminál megnyitása (6.1. rész), a `.gitignore` létrehozása (6.3. rész) és a `bin`, `obj` mappa kivétele (6.8. rész).

A fejezet példája egy új, még repó nélküli konzolos projekt, a `BookShopCLI` (a létrehozását az 5. fejezet elején, „A kiinduló projekt” részben látod).

Ebben a fejezetben a `PS …>` kezdetű sor végére írt szöveg a parancs, amelyet neked kell begépelned (a `PS …>` részt nem), alatta pedig az áll, amit a Git válaszol.

## 6.1. A terminál megnyitása

1. Nyisd meg a projektedet a Visual Studióban.
2. Válaszd a **View → Terminal** menüpontot. Az ablak alján megnyílik egy **Developer PowerShell** fül. (Másik út: a Solution Explorerben jobb klikk a projekten → **Open in Terminal**.)
3. Nézd meg a prompt (a villogó kurzor előtti szöveg) útvonalát: a **projekt mappájában** kell állnod, ott, ahol a `.slnx` (vagy `.sln`) és a `.csproj` fájl van.

<p class="figure"><img src="img/vs/15-view-terminal.png" style="width: 34%" alt="A View menü a Terminal ponttal"></p>

```text
**********************************************************************
** Visual Studio 2026 Developer PowerShell v18.13.1
** Copyright (c) 2026 Microsoft Corporation
**********************************************************************
PS D:\Munka\BookShopCLI>
```

A példákban a prompt útvonalának elejét a rövidség kedvéért három pont jelöli: `PS …\BookShopCLI>`.

Ellenőrizd, hogy jó helyen vagy-e, és hogy a Git telepítve van-e:

```text
PS …\BookShopCLI> dir
PS …\BookShopCLI> git --version
git version 2.47.0.windows.2
```

A `dir` kilistázza a mappa tartalmát: látnod kell benne a solution fájlját (`.slnx`), a `.csproj` fájlt és a `Program.cs`-t. A `git --version` a Git verziószámát írja ki (nálad más szám is állhat ott). Ha ehelyett azt kapod, hogy a `git` nem ismerhető fel parancsként, a Git nincs telepítve a gépen: szólj az oktatódnak.

<div class="trap">

**Tipikus hiba**: rossz mappában adod ki a parancsokat. A terminál abban a mappában indul, amelyik solution éppen nyitva van; ha közben **másik projektet nyitsz meg**, a már nyitott terminál a régi mappában marad. A `git init` ott hoz létre repót, ahol éppen állsz, ezért minden munka előtt nézd meg a promptot. Mappát váltani a `cd` paranccsal tudsz: `cd ..` eggyel feljebb lép, `cd BookShopCLI` belép a megadott mappába.

</div>

## 6.2. A Git „névjegye”

A commitok mellé kerülő név és e-mail-cím lekérdezése:

```text
PS …\BookShopCLI> git config --global user.name
PS …\BookShopCLI> git config --global user.email
```

Ha egyik parancs sem ír ki semmit, nincs beállítva. Ha **más neve** jelenik meg, írd át a sajátodra:

```text
PS …\BookShopCLI> git config --global user.name "Teszt Elek"
PS …\BookShopCLI> git config --global user.email "teszt.elek@email.com"
```

A saját nevedet és a GitHubnál használt e-mail-címedet írd be, idézőjelek között. Ezek a parancsok nem írnak ki semmit; az eredményt az előző két paranccsal ellenőrizheted.

Ha a névjegy hiányzik, a Git az első commitnál megáll, és ezt írja ki:

```text
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
```

Ez nem hiba, hanem kérés: add ki a két `git config` parancsot a saját adataiddal, és ismételd meg a commitot.

<div class="decision">

**Mit jelent a `--global`?** Azt, hogy a beállítás a gép **minden** repójára érvényes, amelyet ez a Windows-felhasználó használ. Ugyanezt a névjegyet látja és használja a Visual Studio is (5.2. rész).

</div>

## 6.3. Helyi repó létrehozása és az első commit

Először nézd meg, van-e már repó a mappában:

```text
PS …\BookShopCLI> git status
fatal: not a git repository (or any of the parent directories): .git
```

Ez az üzenet azt jelenti, hogy itt még nincs repó (ha az 5. fejezet szerint már létrehoztad, akkor a `git status` a repó állapotát írja ki: ugorj a 6.6. részre). Hozd létre:

```text
PS …\BookShopCLI> git init
Initialized empty Git repository in …/BookShopCLI/.git/
```

A Git létrehozott egy rejtett `.git` mappát: ebben tárolja a repó teljes előtörténetét. Ehhez a mappához soha ne nyúlj kézzel.

Mielőtt bármit commitolnál, kell egy **`.gitignore`**, hogy a `bin` és az `obj` mappa ne kerüljön be a repóba:

```text
PS …\BookShopCLI> dotnet new gitignore
The template "dotnet gitignore file" was created successfully.
```

Most nézd meg újra az állapotot:

```text
PS …\BookShopCLI> git status
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore
        BookShopCLI.csproj
        BookShopCLI.slnx
        Program.cs

nothing added to commit but untracked files present (use "git add" to track)
```

Az *Untracked files* (nem követett fájlok) azok, amelyeket a Git lát, de még nem figyel. A parancssorban a commit **két lépés**: előbb kijelölöd, mi kerüljön bele (`git add`), utána elkészíted (`git commit`).

```text
PS …\BookShopCLI> git add .
PS …\BookShopCLI> git status
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   .gitignore
        new file:   BookShopCLI.csproj
        new file:   BookShopCLI.slnx
        new file:   Program.cs
```

A `git add .` végén a **pont** azt jelenti: „minden, ami ebben a mappában és alatta van”. A listában nincs `bin` és `obj`: a `.gitignore` működik.

```text
PS …\BookShopCLI> git commit -m "Első változat"
[master (root-commit) 4c995f5] Első változat
 4 files changed, 501 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 BookShopCLI.csproj
 create mode 100644 BookShopCLI.slnx
 create mode 100644 Program.cs
```

A `-m` után idézőjelek között áll a commit üzenete. A válasz első sorában a hét jegyű kód (itt `4c995f5`) a commit azonosítója; nálad más lesz.

<div class="trap">

**Tipikus hiba**: lemarad a `-m "…"`. Ilyenkor a Git egy szövegszerkesztőt nyit meg a terminálban, és ott várja az üzenetet. Ha ebbe belekerültél: zárd be a megnyílt szerkesztőt mentés nélkül, és add ki újra a parancsot a `-m` kapcsolóval. Ha a szerkesztő a Vim (a terminálban marad, és nem reagál a megszokott módon), nyomd meg az **Esc** billentyűt, írd be: `:q!`, majd nyomj **Enter**t. A commit ilyenkor nem készül el (*Aborting commit due to empty commit message.*), a kijelölt fájlok megmaradnak.

</div>

## 6.4. Üres repó létrehozása a GitHubon

A parancssorból a GitHubon nem tudsz repót létrehozni: azt a weboldalon kell.

1. A GitHubon kattints jobb felül a **+** jelre, és válaszd a **New repository** pontot.
2. ① **Repository name**: a repó neve (ékezet és szóköz nélkül). Ha a név szabad, a mező alatt zöld felirat jelzi.
3. ② **Choose visibility**: a listából válaszd ki a láthatóságot: **Public** vagy **Private**.
4. ③ Az alatta lévő három beállításhoz **ne nyúlj**: az *Add README* kapcsoló maradjon **Off**, az *Add .gitignore* listában **No .gitignore**, az *Add license* listában **No license** álljon. A repónak **üresnek** kell lennie, mert a tartalmát a gépedről töltöd fel.
5. Kattints a ④ **Create repository** gombra.

<p class="figure"><img src="img/common/08-new-repository.png" style="width: 66%" alt="A New repository űrlap kitöltve, a mezők számozva"></p>

A GitHub ekkor egy segédoldalt mutat az üres repóról (*Quick setup*). A **…or push an existing repository from the command line** rész alatt három parancs áll, a te repód címével: ezekre lesz szükséged.

<p class="figure"><img src="img/common/09-quick-setup.png" style="width: 95%" alt="Az üres repó segédoldala a három paranccsal"></p>

<div class="trap">

**Tipikus hiba**: bekapcsolod az *Add README* kapcsolót. Ettől a GitHubon lévő repóban lesz egy commit, ami a gépeden nincs meg, és az első push elakad (*rejected*). Ha így jártál, a legegyszerűbb, ha a GitHubon törlöd a repót (Settings → Danger Zone → Delete this repository), és létrehozod újra, üresen.

</div>

## 6.5. Összekötés és az első feltöltés

Add ki egymás után a három parancsot (a címet a GitHub segédoldaláról másold ki, mert abban a te felhasználóneved és repóneved áll):

```text
PS …\BookShopCLI> git remote add origin https://github.com/<felhasználónév>/BookShopCLI.git
PS …\BookShopCLI> git branch -M main
PS …\BookShopCLI> git push -u origin main
```

| parancs | mit csinál? |
|---|---|
| `git remote add origin <cím>` | Megmondja a helyi repónak, hol van a távoli párja. Az `origin` ennek a címnek a beceneve. |
| `git branch -M main` | Átnevezi az ágat `main`-re (a GitHub így hívja az alapágat). |
| `git push -u origin main` | Feltölti a `main` ágat az `origin`-re. A `-u` megjegyzi az összerendelést: ezután elég annyi, hogy `git push`. |

### A bejelentkező ablak

Az első pushnál a Git megkérdezi, ki vagy. Megjelenik a **Connect to GitHub** ablak (ez a Git hitelesítő segédprogramja, a *Git Credential Manager*):

<p class="figure"><img src="img/common/11-connect-to-github.png" style="width: 42%" alt="A Connect to GitHub ablak: Sign in with your browser és Sign in with a code gomb"></p>

1. Kattints a **Sign in with your browser** gombra.
2. A böngészőben jelentkezz be a GitHubra (ha még nem vagy belépve), majd kattints az **Authorize** gombra.
3. A böngésző jelzi, hogy a hitelesítés sikerült. Térj vissza a Visual Studióba: a terminálban a push magától folytatódik.

A Windows a bejelentkezést megjegyzi (a Hitelesítőadat-kezelőben, `git:https://github.com` néven), ezért a következő pushnál már nem kérdez. Ha a gépen korábban már bejelentkeztél (például a Visual Studióból az 5. fejezet szerint), ez az ablak meg sem jelenik.

A push közben a Git néhány sorban beszámol a feltöltés menetéről (*Enumerating objects*, *Writing objects*…). A sikeres feltöltés végén ezt látod:

```text
To https://github.com/<felhasználónév>/BookShopCLI.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `git status` | `Your branch is up to date with 'origin/main'.` és `nothing to commit, working tree clean` |
| `git remote -v` | Két sor a repód címével (`fetch` és `push`). |
| Frissíted a repó oldalát a böngészőben. | A segédoldal helyén a fájllista látszik: `.gitignore`, `.csproj`, a solution fájlja, `Program.cs`. |

<div class="trap">

**Tipikus hiba**: a Visual Studio **Git Changes** ablaka továbbra is azt írja, hogy a projektnek nincs repója (*Git version control isn't being used yet*). A Visual Studio a nyitott solution mellett nem veszi észre a terminálból létrehozott repót. Zárd be a solutiont (**File → Close Solution**), és nyisd meg újra: ezután a Git Changes ablak is ugyanazt a repót mutatja, és a két fejezet eszközeit vegyesen használhatod.

</div>

## 6.6. A napi menet: status, add, commit, push

Módosítottál valamit, létrehoztál egy `docs` mappát a feladatleírással és egy `data` mappát az adatfájllal. Mentsd el a fájlokat (**Ctrl + Shift + S**), majd:

```text
PS …\BookShopCLI> git status
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   Program.cs

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        data/
        docs/

no changes added to commit (use "git add" and/or "git commit -a")
```

A `git status` a legfontosabb parancsod: mindig megmondja, hol tartasz. Itt azt, hogy egy fájl módosult, és két új mappa van, amelyet a Git még nem követ. (Az **üres** mappa itt meg sem jelenik: a Git csak fájlokat tárol.)

```text
PS …\BookShopCLI> git add .
PS …\BookShopCLI> git commit -m "Adatfájl és feladatleírás"
[main dda222b] Adatfájl és feladatleírás
 3 files changed, 8 insertions(+), 1 deletion(-)
 create mode 100644 data/books.csv
 create mode 100644 docs/feladat.pdf
PS …\BookShopCLI> git push
Enumerating objects: 9, done.
Counting objects: 100% (9/9), done.
Delta compression using up to 20 threads
Compressing objects: 100% (5/5), done.
Writing objects: 100% (7/7), 19.76 KiB | 19.76 MiB/s, done.
Total 7 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (1/1), completed with 1 local object.
To https://github.com/<felhasználónév>/BookShopCLI.git
   4c995f5..dda222b  main -> main
```

A push kimenetéből az utolsó két sor a fontos: hová ment a feltöltés, és melyik commitig jutott (`main -> main`). A fölötte álló sorok a feltöltés menetét mutatják, a számok nálad mások lesznek.

<p class="figure"><img src="img/vs/16-terminal-push.png" style="width: 100%" alt="A Visual Studio terminálja a git push kimenetével"></p>

Ez a négy parancs a napi rutin:

```text
git status                    mi változott?
git add .                     minden változás kijelölése
git commit -m "mit csináltam" mentés a helyi repóba
git push                      feltöltés a GitHubra
```

A commitok listáját bármikor megnézheted:

```text
PS …\BookShopCLI> git log --oneline
dda222b Adatfájl és feladatleírás
4c995f5 Első változat
```

<div class="trap">

**Tipikus hiba**: a `git log` után „beragad” a terminál: a lista alatt **(END)** vagy egy kettőspont áll, és hiába gépelsz, a prompt nem jön vissza. Nem fagyott le semmi: a Git a hosszabb kimeneteket (egyes gépeken a rövideket is) lapozva mutatja, és a lapozóból ki kell lépni. Nyomd meg a **q** betűt. Lapozni a szóközzel és a nyílbillentyűkkel tudsz. Ugyanez történhet a `git diff`, a `git show` és a `git branch -a` után is.

</div>

<div class="trap">

**Tipikus hiba**: a `git commit` után azt hiszed, készen vagy. Nézd meg a `git status` kimenetét: ha azt írja, `Your branch is ahead of 'origin/main' by 1 commit`, akkor a commit még csak a gépeden van. A `git push` viszi fel.

</div>

## 6.7. Letöltés és klónozás

**Meglévő repó frissítése** (a másik gépről feltöltött változások lehozása) a munka elején:

```text
PS …\BookShopCLI> git pull
Already up to date.
```

Az *Already up to date.* azt jelenti, hogy a GitHubon nincs újabb commit, mint a gépeden. Ha van, a Git felsorolja a lehozott változásokat.

**Klónozás** olyan gépre, ahol a repó még nincs meg. Lépj abba a mappába, ahová tenni szeretnéd (például `cd C:\Munka`), és add ki:

```text
PS C:\Munka> git clone https://github.com/<felhasználónév>/BookShopCLI.git
Cloning into 'BookShopCLI'...
```

A Git létrehoz egy `BookShopCLI` mappát a repó teljes tartalmával. Ezután nyisd meg benne a solution fájlját a Visual Studióval.

## 6.8. Ha nincs `.gitignore`, és a `bin`, `obj` már felkerült

Ha a repót `.gitignore` nélkül hoztad létre, a Git a `bin` és az `obj` mappát is követi. A `.gitignore` utólagos létrehozása önmagában nem elég, mert amit a Git egyszer követni kezdett, azt tovább követi. A javítás:

```text
PS …\PetShopCLI> dotnet new gitignore
PS …\PetShopCLI> git rm -r --cached .
PS …\PetShopCLI> git add .
PS …\PetShopCLI> git commit -m "bin és obj eltávolítása a repóból"
PS …\PetShopCLI> git push
```

A `git rm -r --cached .` **nem töröl fájlt a gépedről**: csak azt mondja a Gitnek, hogy felejtsen el mindent, amit eddig követett. A `git add .` ezután újra felvesz mindent, de most már a `.gitignore` szabályai szerint, a `bin` és az `obj` nélkül.

## 6.9. Hibaüzenetek

| Mit ír ki a Git? | Mit jelent? | Mit tegyél? |
|---|---|---|
| `fatal: not a git repository (or any of the parent directories): .git` | Abban a mappában, ahol állsz, nincs repó. | Rossz mappában vagy (`cd`), vagy még nem volt `git init`. |
| `Author identity unknown` … `Please tell me who you are.` | Hiányzik a Git névjegye. | 6.2. rész: a két `git config` parancs, majd újra commit. |
| `nothing to commit, working tree clean` | Nincs mit commitolni: nem változott semmi a legutóbbi commit óta. | Ha dolgoztál, nem mentetted el a fájlokat (**Ctrl + Shift + S**). |
| `error: remote origin already exists.` | A távoli cím már be van állítva. | Nem kell újra megadni. A jelenlegit a `git remote -v` mutatja; rossz címet a `git remote set-url origin <cím>` javít. |
| `error: src refspec main does not match any` | Nincs `main` nevű ágad (még `master` a neve), vagy még egyetlen commit sincs. | `git branch -M main`; ha nincs commit: `git add .` és `git commit -m "…"`, majd újra push. |
| `fatal: No configured push destination.` | A helyi repó nem tudja, hová töltsön fel. | 6.5. rész: `git remote add origin <cím>`, majd `git push -u origin main`. |
| `fatal: The current branch main has no upstream branch.` | A távoli cím megvan, de a `main` ágat még nem töltötted fel, ezért a Git nem tudja, hová tartozik. | `git push -u origin main` (6.5. rész); utána már elég a `git push`. |
| `! [rejected] main -> main (fetch first)` … `Updates were rejected because the remote contains work that you do not have locally.` | A GitHubon van olyan commit, ami nálad nincs (másik gépről töltötted fel, vagy a weben hoztad létre). | `git pull`, utána `git push`. Ha szövegszerkesztő nyílik meg, az összefésülés üzenetét kéri: a kilépést a 8.8. rész mutatja meg. Ha ez az **első** feltöltés, a GitHubon nem üres a repó: 6.4. rész, „Tipikus hiba”. |
| `fatal: Need to specify how to reconcile divergent branches.` | A `git pull` nem tudja, hogyan fésülje össze a két gépen készült commitokat. | `git pull --no-rebase --no-edit`, utána `git push`. (A `--no-edit` miatt nem nyílik meg szövegszerkesztő.) |
| A lista alatt `(END)` vagy `:` áll, és a terminál nem fogad parancsot. | Nyitva van a Git lapozója (például `git log` után). | Nyomd meg a **q** betűt. |
| A `git status` listájában ilyen név áll: `"\303\241rv\303\255z.txt"` | Nem hiba: ékezetes fájlnév (itt: `árvíz.txt`). A Git az ékezetes betűket kódszámokkal írja ki. | Nincs teendőd; a GitHubon a név helyesen látszik. Egyszerűbb, ha a fájlok nevében nem használsz ékezetet. |
| `fatal: User cancelled dialog.`, utána a terminál ezt kérdezi: `Username for 'https://github.com':` | Bezártad a *Connect to GitHub* ablakot, a Git ezért a terminálban kérné a nevet és a jelszót (jelszóval a GitHub nem enged feltölteni). | **Ctrl + C**, majd add ki újra a `git push` parancsot, és az ablakban jelentkezz be a böngészővel. |
| `remote: Repository not found.` | Rossz a cím, vagy privát a repó, és nem azzal a fiókkal vagy belépve, amelyik látja. | Ellenőrizd a címet (`git remote -v`) és a Hitelesítőadat-kezelőt. |
| `remote: Permission to … denied to …` (403) | A gépen más GitHub-fiók bejelentkezése van eltárolva. | Hitelesítőadat-kezelő: a `git:https://github.com` bejegyzés eltávolítása (7.4. rész), majd újra `git push`. |

<!-- pdf-page-break -->

## 6.10. Parancsok egy helyen

| mikor? | parancs |
|---|---|
| **egyszer, gépenként** | `git config --global user.name "Név"` |
| | `git config --global user.email "cím"` |
| **egyszer, projektenként** | `git init` |
| | `dotnet new gitignore` |
| | `git add .` |
| | `git commit -m "Első változat"` |
| | `git remote add origin https://github.com/<felhasználónév>/<repónév>.git` |
| | `git branch -M main` |
| | `git push -u origin main` |
| **minden munkamenet elején** | `git pull` |
| **minden munkamenet végén** | `git status` |
| | `git add .` |
| | `git commit -m "mit csináltam"` |
| | `git push` |
| **új gépen** | `git clone https://github.com/<felhasználónév>/<repónév>.git` |
| **ha elakadtál** | `git status` (mindig ezzel kezdd), `git log --oneline`, `git remote -v` |

# 7. fejezet: a repó a GitHub weboldalán

| | |
|---|---|
| **Témakör** | A repó főoldala és linkje, közreműködő felvétele privát repóhoz, láthatóság váltása, kijelentkezés közös gépen |
| **Előfeltétel** | feltöltött repó (3–6. fejezet valamelyike szerint) |
| **Időigény** | 10 perc |

Amit ebben a fejezetben csinálsz, ahhoz nem kell fejlesztőkörnyezet: minden a böngészőben történik, a github.com oldalon.

## 7.1. A repó a böngészőben

A feltöltött repó a `https://github.com/<felhasználónév>/<repónév>` címen érhető el. Ez a repó **főoldala**: itt látszik a fájlok és mappák listája.

<p class="figure"><img src="img/common/02-repo-page.png" style="width: 90%" alt="Egy repó főoldala a GitHubon, a fontos részek számozva"></p>

Amit a főoldalon ellenőrizni tudsz:

- ① **A repó neve mellett** a `Public` vagy a `Private` felirat áll.
- ② **A fájllista fölött** az utolsó commit szerzője, üzenete és ideje látszik. Ha ez nem az, amit az imént írtál, a push nem ment fel.
- ③ **A fájllistában** ott vannak a mappáid és fájljaid. Egy mappára kattintva belelátsz, egy fájlra kattintva a tartalmát is megnézheted.
- ④ A zöld **Code** gomb alatt találod a klónozáshoz szükséges címet.

A repó **linkje** a böngésző címsorában áll, amíg a főoldalon vagy. Ezt másold ki, ha el kell küldened valakinek. (A zöld **Code** gomb alatt a **HTTPS** cím ugyanez, `.git` végződéssel: az a klónozáshoz kell.)

<div class="trap">

**Tipikus hiba**: nem a repó, hanem a **profilod** linkjét küldöd el (`https://github.com/<felhasználónév>`). Abból az oktatódnak kell kitalálnia, melyik repóra gondoltál. A jó linkben a felhasználónév után ott a repó neve is.

</div>

## 7.2. Az oktatód felvétele közreműködőnek (privát repó)

A privát repót csak az látja, akit **közreműködőként** (collaborator) felveszel. Ehhez az oktatód **GitHub-felhasználónevét** kell tudnod: kérdezd meg tőle, vagy nézd meg, mit adott meg a feladatlapon. Ebben az útmutatóban a példa a `JuhaszZoltan` felhasználónév; ha más az oktatód, az ő nevét írd be.

1. Nyisd meg a repó főoldalát, és kattints fent a ① **Settings** fülre. (Ha nem látod, a fülsor végén a **…** alatt találod. Ha ott sincs, nem a saját repódat nézed, vagy nem vagy bejelentkezve.)
2. A bal oldali menüben kattints a ② **Collaborators** pontra. A GitHub itt újra kérheti a jelszavadat.
3. Kattints az ③ **Add people** gombra.

<p class="figure"><img src="img/common/03-collaborators.png" style="width: 95%" alt="A Settings fül Collaborators oldala az Add people gombbal"></p>

4. A keresőmezőbe írd be az oktatód felhasználónevét, és **válaszd ki a találati listából**. Nézd meg a profilképet és a teljes nevet is: hasonló nevű fiókból több is lehet.
5. Kattints a zöld **Add \<felhasználónév\>** gombra.

<p class="figure"><img src="img/common/04-add-people.png" style="width: 55%" alt="Az Add people ablak a kiválasztott felhasználóval és a zöld Add gombbal"></p>

A felvett személy mellett ekkor a **Pending Invite** (függő meghívó) felirat áll, a neve alatt pedig ez: *Awaiting … response*. Ez azt jelenti, hogy a GitHub meghívót küldött neki, de ő még nem fogadta el. **Amíg el nem fogadja, nem látja a repódat.** A meghívó néhány napig érvényes; ha lejár, ugyanitt újra el tudod küldeni.

<p class="figure"><img src="img/common/05-pending-invite.png" style="width: 90%" alt="A közreműködők listája a Pending Invite állapotú meghívóval"></p>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod a repó **Settings → Collaborators** oldalát. | Az oktatód felhasználóneve szerepel a listában (előbb *Pending Invite* felirattal, az elfogadás után anélkül). |
| A repó linkjét megnyitod egy **privát böngészőablakban** (ahol nem vagy bejelentkezve). | 404-es hibaoldal. Ez privát repónál így helyes: kívülálló nem láthatja. |

<div class="trap">

**Tipikus hiba**: elgépelt vagy hasonló nevű felhasználót veszel fel. Ilyenkor egy idegen kap hozzáférést a munkádhoz, az oktatód pedig nem. A felvétel előtt mindig nézd meg a profilképet és a nevet; a tévesen felvett személyt ugyanezen az oldalon, a sora végén álló piros kuka ikonnal távolíthatod el.

</div>

## 7.3. Láthatóság váltása

Ha a repó privát lett, pedig publikusat kértek (vagy fordítva), nem kell újat létrehoznod.

1. A repó főoldalán: **Settings** fül. A bal oldali menüben a **General** pont van kiválasztva: maradj ezen.
2. Görgess az oldal **aljára**, a piros keretes **Danger Zone** részhez.
3. A **Change repository visibility** sorban kattints a **Change visibility** gombra, és válaszd a **Change to public** vagy a **Change to private** lehetőséget.
4. A GitHub több lépésben megerősítést kér (el kell olvasnod és jóvá kell hagynod, mivel jár a váltás), a végén a jelszavadat is kérheti.

<p class="figure"><img src="img/common/06-change-visibility.png" style="width: 85%" alt="A Danger Zone a Change visibility gombbal és a lenyitott menüvel"></p>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Visszamész a repó főoldalára. | A repó neve mellett az új láthatóság (`Public` vagy `Private`) áll. |
| Publikus repónál: megnyitod a linket privát böngészőablakban. | A repó bejelentkezés nélkül is megnyílik. |

## 7.4. Közös gépen: jelentkezz ki a végén

Erre a részre csak akkor van szükséged, ha a gépen **ugyanazt a Windows-felhasználót többen használjátok**. Ha mindenki a saját Windows-fiókjával lép be, a bejelentkezéseid és a Git névjegye a saját fiókodban maradnak, más nem fér hozzájuk: ilyenkor nincs teendőd.

Közösen használt Windows-felhasználónál viszont, ha bejelentkezve maradsz, a következő ember **a te nevedben** tud feltölteni a GitHubra, és hozzáfér a privát repóidhoz. A munka végén ezért négy dolgot kell elvégezned:

1. **A böngészőben:** a GitHub jobb felső sarkában a profilképed → **Sign out**.
2. **A fejlesztőkörnyezetben:** a Visual Studióban az 5.9., a Visual Studio Code-ban a 3.9. rész mutatja meg, hol.
3. **A Windowsban tárolt bejelentkezésnél:** nyisd meg a Start menüt, írd be: **Hitelesítőadat-kezelő** (angol Windowson: *Credential Manager*), és válaszd a **Windows rendszerbeli hitelesítő adatok** (*Windows Credentials*) csempét. Az **Általános hitelesítő adatok** alatt keresd meg a `git:https://github.com` bejegyzést, nyisd le a sor végi nyíllal, és kattints az **Eltávolítás** (*Remove*) hivatkozásra. Ha a listában *GitHub for Visual Studio* kezdetű bejegyzést is látsz, azt is távolítsd el.
4. **A Git névjegyénél:** ha a gépen te állítottad be a nevedet és az e-mail-címedet (a Visual Studiónál 5.2. vagy 6.2., a Visual Studio Code-nál 3.2. vagy 4.2. rész), töröld, különben a következő ember commitjai a te neveddel készülnek. A terminálban: `git config --global --unset user.name` és `git config --global --unset user.email`.

<p class="figure"><img src="img/common/07-credential-manager.png" style="width: 60%" alt="A Hitelesítőadat-kezelő a lenyitott git:https://github.com bejegyzéssel és az Eltávolítás hivatkozással"></p>

<div class="trap">

**Tipikus hiba**: közösen használt Windows-felhasználónál valaki más maradt bejelentkezve. Ilyenkor a push „sikerül”, de vagy az ő nevében megy fel, vagy 403-as hibát kapsz (nincs jogod az ő nevében a saját repódba írni). Ha a feltöltésnél nem kért tőled bejelentkezést a gép, pedig először használod, nézd végig ezt a négy pontot, mielőtt dolgozni kezdesz.

</div>

# 8. fejezet: csoportmunka: ágak, összefésülés, szinkron

| | |
|---|---|
| **Témakör** | Közös repó több emberrel: ág létrehozása és váltás, az ág feltöltése, Fetch, Pull, Push és Sync, összefésülés, ütközés feloldása; a Visual Studio felületéről és parancsokkal |
| **Előfeltétel** | feltöltött repó (3–6. fejezet valamelyike szerint); közreműködők felvétele (7.2. rész) |
| **Időigény** | első alkalommal 45–60 perc |

Eddig egyedül dolgoztál, egyetlen ágon: commit, push, kész. Csapatban ez kevés. Ha hárman ugyanabba az ágba töltötök fel, mindenki megkapja a többiek félkész munkáját, a program hol fordul, hol nem, és előbb-utóbb valaki felülírja a másikét. A megoldás az, hogy **mindenki a saját ágán dolgozik**, és csak a kész, kipróbált rész kerül be a közös ágba.

A fejezet két úton megy végig ugyanazon:

- a **8.3–8.7. rész** a Visual Studio felületét mutatja, a példa az 5. fejezet `FlowerShopCLI` projektje (az alapága `master`);
- a **8.8. rész** ugyanezt parancsokkal, a példa a 6. fejezet `BookShopCLI` projektje (az alapága `main`).

A parancsok a Visual Studio Code termináljában (és bármelyik másik terminálban) ugyanígy működnek. Ha Visual Studio Code-ban dolgozol, a 8.1., a 8.2. és a 8.8–8.11. részt olvasd el.

Az alapág neve nálad `main` vagy `master` lehet. A kettő között nincs működésbeli különbség: mindig azt a nevet használd, amelyik a te repódban van.

## 8.1. Mi az ág, és mire jó?

Az **ág** (branch) a commitok egy sora, saját névvel. Amikor új ágat nyitsz, az a pillanatnyi állapotból indul, de az ezután készülő commitjaid **csak ezen az ágon** jelennek meg. Az alapág addig nem változik, amíg a saját ágadat bele nem fésülöd.

```text
main             A ─── B ─────────── E ─── M
                        \                 /
opening-hours            C ─── D ────────
```

Az ábrán `A` és `B` a közös kiindulás. `C` és `D` a te commitjaid a saját ágadon (`opening-hours`). Közben a csapattársad munkája (`E`) bekerült az alapágba. `M` az összefésülés: ettől kezdve az alapágban benne van a te munkád is, és az övé is.

<div class="decision">

**Egy hasonlat**: a csoportmunka olyan, mint egy közösen készített videó. Mindenki a saját jelenetét veszi fel és vágja meg a saját eszközén (saját ág), a kész jelenetek pedig egy közös videóba kerülnek (összefésülés az alapágba). Ha ketten ugyanazt a jelenetet vettétek fel kétféleképpen, el kell döntenetek, melyik marad, vagy hogyan lesz a kettőből egy (ütközés).

</div>

| fogalom | mit jelent |
|---|---|
| **alapág** (`main` vagy `master`) | A közös, mindig működő változat. Ide csak kész, kipróbált munka kerül. |
| **munkaág** (feature branch) | Egy feladatra nyitott ág. A feladat végén beolvad az alapágba, utána törölhető. |
| **váltás** (checkout, switch) | Átállás egy másik ágra. A mappádban a fájlok ilyenkor annak az ágnak az állapotára cserélődnek. |
| **összefésülés** (merge) | Egy ág commitjainak beolvasztása abba az ágba, amelyiken éppen állsz. |
| **ütközés** (merge conflict) | Ugyanazt a sort két ágon kétféleképpen írták át. A Git ilyenkor nem dönt helyetted: megáll, és neked kell megmondanod, mi maradjon. |
| **fetch** | Lekérdezi, mi újság a GitHubon, de a fájljaidhoz nem nyúl. |
| **pull** | Lehozza a GitHubról az újabb commitokat, és beolvasztja őket abba az ágba, amelyiken állsz. |
| **sync** | Pull, utána push, egy lépésben. |
| **pull request** | A GitHub weboldalán kért összefésülés, amelyet a csapat a beolvasztás előtt megnézhet. |

<div class="trap">

**Tipikus hiba**: „Eltűnt a munkám!” Nem tűnt el, csak **másik ágon állsz**. Váltáskor a mappádban a fájlok tényleg kicserélődnek: amit az egyik ágon commitoltál, azt a másikon nem látod, amíg össze nem fésülöd. Mielőtt megijedsz, nézd meg, melyik ágon vagy (8.3. rész), és válts vissza.

</div>

## 8.2. A csapat közös repója

A csapatnak **egyetlen közös repója** van a GitHubon, és mindenki ebből dolgozik a saját gépén.

1. **Egyvalaki** (a repó gazdája) létrehozza a repót, és feltölti a kiinduló projektet (3–6. fejezet valamelyike szerint).
2. A gazda felveszi a csapattársakat **közreműködőnek**: a lépések ugyanazok, mint az oktató felvételénél (7.2. rész). A közreműködő nemcsak látja a repót, hanem fel is tölthet bele.
3. A csapattársak **elfogadják a meghívót**: a GitHub e-mailt küld róla (**View invitation** gomb), a megnyíló oldalon (*… invited you to collaborate on …*) az **Accept invitation** gombra kell kattintani. Ha az e-mail nem érkezik meg, a meghívó a repó címéből is megnyitható: bejelentkezve írd a cím végére, hogy `/invitations`. Az elfogadás után a repó főoldala nyílik meg, fölötte ezzel az üzenettel: *You now have push access to the … repository.* Amíg valaki nem fogadta el a meghívót, nem tud feltölteni.
4. Minden csapattárs **klónozza** a repót a saját gépére (Visual Studio Code: 3.8. rész; Visual Studio: 5.8. rész; terminál: 4.7. vagy 6.7. rész). Más repóját a címével lehet klónozni: a gazda küldje el a repó linkjét.
5. Mindenki a **saját GitHub-fiókjával** jelentkezik be, és a **saját névjegyét** állítja be (Visual Studio Code: 3.1. és 3.2. rész; Visual Studio: 5.1. és 5.2. rész). Csoportmunkánál a commitok szerzője mutatja meg, ki mit készített: ha mindenki ugyanazzal a fiókkal vagy névvel dolgozik, ez nem derül ki.

<p class="figure"><img src="img/common/10-accept-invitation.png" style="width: 46%" alt="A meghívó oldala a GitHubon: Accept invitation és Decline invitation gomb"></p>

<div class="decision">

**Miben egyezzetek meg az elején?** Néhány perc megbeszélés sok ütközést megspórol:

- **ki melyik feladaton dolgozik**, és az melyik fájlokat érinti (minél kevesebb a közös fájl, annál kevesebb az ütközés);
- **hogyan nevezitek el az ágakat**: angolul, kisbetűvel, szóköz és ékezet nélkül, kötőjellel tagolva, a feladatról elnevezve (`opening-hours`, `price-list`, `login-form`);
- **az alapágba senki nem commitol közvetlenül**: oda csak összefésüléssel kerül munka, és csak olyan, ami fordul és fut.

</div>

<div class="trap">

**Tipikus hiba**: a csapat nem közös repót használ, hanem a fájlokat küldözgeti egymásnak (zipben, üzenetben), vagy mindenki külön repót nyit. Így senki nem tudja, melyik a legfrissebb változat, és a munkák összerakása a végén kézzel történik. Egy közös repó, mindenkinek saját ág: ennyi az egész.

</div>

## 8.3. Új ág létrehozása és váltás az ágak között

Mielőtt ágat nyitsz, hozd le a legfrissebb állapotot: állj az alapágon, és **Git → Pull**. Az új ág abból az állapotból indul, amelyik éppen a gépeden van.

1. Válaszd a **Git → New Branch…** menüpontot. Megnyílik a **Create a new branch** ablak.
2. ① **Branch name**: az új ág neve, például `opening-hours`.
3. ② **Based on**: az az ág, amelyikből az új elágazik. Itt az alapágnak kell állnia (`master`).
4. ③ A **Checkout branch** négyzet maradjon bejelölve: így a Visual Studio rögtön át is vált az új ágra.
5. Kattints a **Create** gombra (amíg az ágnak nincs neve, a gomb szürke).

<p class="figure"><img src="img/vs/17-new-branch.png" style="width: 56%" alt="A Create a new branch ablak kitöltve: Branch name, Based on, Checkout branch"></p>

Hogy **melyik ágon állsz**, azt két helyen látod: a **Git Changes** ablak tetején az ágválasztóban, és a Visual Studio ablakának jobb alsó sarkában, az állapotsorban. Mindkét helyen az ág nevére kattintva megnyílik az ágak listája. A **Locals** fülön a gépeden lévő ágak állnak (az aktuális félkövér), a **Remotes** fülön a GitHubon lévők. **Váltani** úgy tudsz, hogy a listában a másik ágra kattintasz. A lista tetején a **Filter branches** mezőben keresni lehet, a **New Branch** gombbal pedig innen is nyitható új ág.

<p class="figure"><img src="img/vs/18-branch-picker.png" style="width: 38%" alt="Az állapotsor ágválasztója lenyitva: Filter branches, New Branch, Locals és Remotes fül, a helyi ágak listája"></p>

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A létrehozás után megnézed a Git Changes ablak tetejét. | Az ágválasztóban az új ág neve áll (`opening-hours`). |
| Lenyitod az ágválasztót. | A helyi ágak között ott van az alapág és az új ág is. |
| Átváltasz az alapágra, majd vissza. | A szerkesztőben a fájlok tartalma az ágnak megfelelően változik. |

<div class="trap">

**Tipikus hiba**: úgy váltasz ágat, hogy a módosításaidat nem commitoltad. A Visual Studio ilyenkor megkérdezi, mi legyen velük (**Checkout '…'** ablak: *You have 1 uncommitted file. What do you want to do?*), és könnyű rosszul választani. Az előre bejelölt **Bring the changes to '…'** a félkész munkádat átviszi a másik ágra. A **Stash the changes** félreteszi (később elő kell venni). A **Discard changes (force checkout)** **véglegesen eldobja**. Ha ezt az ablakot látod, kattints a **Cancel** gombra, commitolj, és csak utána válts: a Git Changes ablakban a *Changes* lista legyen üres.

</div>

## 8.4. Munka az ágon: commit és az ág feltöltése

Az ágon ugyanúgy dolgozol, mint eddig (5.5. rész): módosítasz, mentesz, a Git Changes ablakban üzenetet írsz, és **Commit All and Push**.

A példában a `Program.cs` harmadik sorát írjuk át az `opening-hours` ágon:

```text
Console.WriteLine("Nyitva: hétfőtől vasárnapig, 8 és 18 óra között.");
```

Az első feltöltésnél az ág a GitHubon még nem létezik: a **Push** hozza létre, külön kérdés nélkül. Ettől kezdve a csapattársaid is látják, és te is eléred másik gépről. (Amíg az új ágat nem töltötted fel, a Git Changes ablak tetején a Pull és a Sync ikon szürke: nincs honnan lehozni.)

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A feltöltés után megnézed a Git Changes ablakot. | Kék sáv: *Successfully pushed opening-hours to origin.* Mellette két hivatkozás áll (*Pull request: Create in Visual Studio \| Create in browser*): ezekkel most nincs teendőd (8.6. rész). |
| A böngészőben megnyitod a repó főoldalát. | A fájllista fölött az ágak száma eggyel nőtt (*2 Branches*). Az ágválasztóban (a `master` feliratú gomb) kiválasztható az `opening-hours`. |
| A GitHubon az alapágat nézed. | A `Program.cs` még a régi: a módosításod csak a saját ágadon van meg. |

<div class="trap">

**Tipikus hiba**: az alapágon kezdesz el dolgozni, mert elfelejtettél ágat nyitni. Amíg nem commitoltál, nincs baj: nyisd meg most az ágat (**Git → New Branch…**), a módosításaid átkerülnek rá. Ezért érdemes minden commit előtt ránézni az ág nevére a Git Changes ablak tetején.

</div>

## 8.5. Szinkron: Fetch, Pull, Push, Sync

A Git Changes ablak tetején, az ágválasztó mellett négy ikon áll, alattuk egy számpár. Ugyanezek a műveletek a **Git** menüben is megvannak.

| művelet | mit csinál? | mikor használd? |
|---|---|---|
| **Fetch** | Lekérdezi, van-e újdonság a GitHubon. A fájljaidhoz nem nyúl. | Bármikor: veszélytelen. Ebből látod, hogy a csapattársaid töltöttek-e fel valamit. |
| **Pull** | Lehozza az újabb commitokat, és beolvasztja őket abba az ágba, amelyiken állsz. | Munka elején, és összefésülés előtt az alapágon. |
| **Push** | Felküldi a commitjaidat a GitHubra. | Commit után. |
| **Sync** (*Pull then Push*) | Előbb Pull, utána Push. | Ha mindkettőre szükség van. |

A képen ① a négy ikon, balról jobbra: Fetch, Pull, Push, Sync; ② a számpár. A számpár első tagja a **kimenő**, a második a **bejövő** commitok száma. `2 / 0`: két commitod van, amelyet még nem töltöttél fel. `0 / 1` (a képen): a GitHubon egy olyan commit van, amely nálad még nincs meg.

<p class="figure"><img src="img/vs/19-git-changes-sync.png" style="width: 38%" alt="A Git Changes ablak teteje: ágválasztó, a Fetch, Pull, Push és Sync ikon, alattuk a számpár egy bejövő committal"></p>

A Pull után kék sáv jelzi, hogy megérkeztek a commitok (*Repository updated to commit …*), és a számpár visszaáll `0 / 0`-ra.

Mind a négy művelet **arra az ágra vonatkozik, amelyiken állsz**. Ha az `opening-hours` ágon nyomsz Pullt, az az `opening-hours` ág GitHubon lévő változatát hozza le, nem az alapágét.

**A csapattársad ága.** Ha a csapattársad feltöltött egy ágat, és ki szeretnéd próbálni: **Fetch**, majd az ágválasztó listájában a **Remotes** fülön keresd meg (`origin/…`), és kattints rá. A Visual Studio létrehozza a helyi párját, és átvált rá.

<div class="trap">

**Tipikus hiba**: a bejövő commitok száma 0, ezért azt hiszed, nincs újdonság. A számpár a **legutóbbi Fetch** állapotát mutatja. Ha rég volt, előbb kattints a **Fetch** ikonra, és utána nézd meg a számot.

</div>

## 8.6. Összefésülés: a kész ág beolvasztása az alapágba

Elkészültél a feladattal, a program fordul és fut. Most kerül be a munkád az alapágba.

1. Az ágadon **commitolj és tölts fel mindent**: a *Changes* lista legyen üres, a számpár `0 / 0`.
2. **Válts át az alapágra** (`master`).
3. **Pull**: hozd le, amit a csapattársaid közben beolvasztottak.
4. Válaszd a **Git → Manage Branches** menüpontot. Megnyílik a **Git Repository** ablak: ① bal oldalon a **Branches / Tags** fa (a helyi ágak, alattuk a `remotes/origin` csoportban a GitHubon lévők), ② jobb oldalon a kijelölt ág commitjainak listája.

<p class="figure"><img src="img/vs/20-git-repository-branches.png" style="width: 95%" alt="A Git Repository ablak: bal oldalon az ágak fája, jobb oldalon a commitok listája a Graph oszloppal"></p>

5. Az ágak fájában kattints **jobb gombbal** a beolvasztandó ágra (`opening-hours`), és válaszd a **Merge 'opening-hours' into 'master'** pontot.

<p class="figure"><img src="img/vs/21-merge-menu.png" style="width: 50%" alt="Az ág jobb gombos menüje a Merge 'opening-hours' into 'master' ponttal"></p>

6. Megnyílik a **Merge branches** ablak. ① Ha a Visual Studio már előre látja, hogy ütközés lesz, itt jelzi (*1 file with potential conflicts.*); a sort lenyitva azt is megmutatja, melyik fájlban. ② Az *Automatically commit changes after the merge if there are no conflicts* négyzet maradjon bejelölve: ha nincs ütközés, az összefésülés commitja magától elkészül. ③ Kattints a **Merge Manually** gombra. (Az **Auto Resolve** gombot hagyd: az ütközésről nektek kell döntenetek. Ha a Visual Studio nem jelez várható ütközést, az ablak gombjai mások lehetnek: azzal a gombbal indítsd az összefésülést, amelyik ott az alapértelmezett.)

<p class="figure"><img src="img/vs/22-merge-branches.png" style="width: 56%" alt="A Merge branches ablak: a várható ütközés jelzése, az automatikus commit négyzete és a Merge Manually gomb"></p>

7. Ha a két ágon nem ugyanazokat a sorokat módosítottátok, az összefésülés magától elkészül. Ha ütközés van, a 8.7. rész szerint folytasd.
8. **Futtasd a programot** (**Ctrl + F5**): az alapágon mindig működő változatnak kell lennie.
9. **Push**: az összefésült alapág felkerül a GitHubra.

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az összefésülés után megnézed a Git Repository ablakban az alapág commitjait. | A listában ott vannak az ágad commitjai is. Ha az alapágon közben más is történt, a lista tetején egy külön összefésülő commit áll, és a **Graph** oszlop mutatja, hol ágazott el és hol futott össze a két ág. |
| Megnyitod a módosított fájlt. | Benne van a te módosításod, és a csapattársaidé is. |
| A Push után megnézed a repót a GitHubon, az alapágon. | A fájllista fölött az összefésülés vagy az utolsó commitod üzenete áll. |

<p class="figure"><img src="img/vs/25-history-after-merge.png" style="width: 90%" alt="Az alapág commitjai az összefésülés után: a Graph oszlopban az elágazás és az összefutás"></p>

<div class="decision">

**Melyik irányba fésülsz?** A változás mindig **abba az ágba kerül, amelyiken állsz**. Két irányra lesz szükséged:

- **saját ág → alapág**: a kész munkád beolvasztása. Az alapágon állsz, és a saját ágadat fésülöd bele (ezt csináltuk most).
- **alapág → saját ág**: frissítés. Ha több napig dolgozol egy ágon, közben a többiek munkája bekerül az alapágba. Állj a saját ágadra, és fésüld bele az alapágat: így az esetleges ütközést a saját ágadon oldod fel, nyugodtan, nem pedig a közös ágon.

</div>

<div class="decision">

**Jó tudni**: az összefésülést a GitHub weboldalán is kérheted, ez a **pull request**. Az ág feltöltése után a repó főoldalán sárga sáv jelenik meg a **Compare & pull request** gombbal (a Visual Studio a Push utáni kék sávban szintén felkínálja: *Create in browser*); a megnyíló oldalon a **Create pull request** gomb hozza létre a kérést. A csapattársaid megnézhetik, mit változtattál, és ha rendben van, a **Merge pull request**, majd a **Confirm merge** gomb fésüli be az alapágba. Utána a gépeden válts az alapágra, és **Pull**. Akkor érdemes így dolgozni, ha a csapatban megegyeztek, hogy az alapágba csak olyan munka kerül, amelyet más is átnézett. A teljes menetet, a kódátnézéssel együtt, a 10. fejezet mutatja meg.

</div>

**Az ág törlése.** A beolvasztott ágra már nincs szükség. A Git Repository ablak ágfájában jobb gombbal kattints rá, és válaszd a **Delete** pontot (közben nem állhatsz rajta). A GitHubon lévő párját a `remotes/origin` alatt ugyanígy törölheted. A commitok nem vesznek el: az alapág már tartalmazza őket.

## 8.7. Ütközés és a feloldása

Ütközés akkor keletkezik, ha **ugyanazt a sort** (vagy egymás melletti sorokat) két ágon kétféleképpen módosították. A példában te az `opening-hours` ágon ezt írtad:

```text
Console.WriteLine("Nyitva: hétfőtől vasárnapig, 8 és 18 óra között.");
```

A csapattársad munkája közben bekerült az alapágba, és ő ugyanezt a sort így írta át:

```text
Console.WriteLine("Nyitva: hétfőtől szombatig, 7 és 19 óra között.");
```

A Git nem tudhatja, melyik a jó (vagy hogy mindkettőből kell-e valami), ezért az összefésülés **megáll**. Ez nem hiba, és semmi nem veszett el: a Git azt kéri, hogy te dönts.

A **Merge Manually** gomb után a Git Repository ablak tetején sárga sáv jelenik meg: *Merge completed with conflicts in the 'FlowerShopCLI' repository. Resolve the conflicts and commit the results.* A Git Changes ablak is megváltozik: ① az ágválasztó alatt ez áll: *Merge in progress with conflicts*; ② a commit gombja szürke, mellette megjelent az **Abort** gomb; ③ az **Unmerged Changes** lista mutatja az ütköző fájlokat (*Program.cs [both modified]*: mindkét ágon módosult).

<p class="figure"><img src="img/vs/23-merge-conflict.png" style="width: 38%" alt="A Git Changes ablak ütközéskor: Merge in progress with conflicts, Abort gomb, Unmerged Changes lista"></p>

1. Az **Unmerged Changes** listában kattints duplán az ütköző fájlra (`Program.cs`). Megnyílik az összefésülő szerkesztő (**Merge Editor**); a tetején látod, hány ütközés van a fájlban, és mennyi van még hátra (*1 Conflict (1 Remaining)*).
2. A szerkesztő három részből áll. ① Fent balra az **Incoming** (bejövő): annak az ágnak a változata, amelyet beolvasztasz (`opening-hours`). ② Fent jobbra a **Current** (jelenlegi): annak az ágnak a változata, amelyiken állsz (`master`). ③ Alul a **Result** (eredmény): ami a fájlba kerül.
3. Az ütköző sor előtt mindkét oldalon **jelölőnégyzet** áll. Pipáld ki azt az oldalt, amelyik kell: a sor átkerül a **Result** részbe. Ha mindkettőt kipipálod, mindkét sor bekerül, egymás alá. A **Result** részben kézzel is szerkesztheted a sort.
4. **Olvasd el a Result részt.** A végeredménynek értelmes, forduló kódnak kell lennie. A példában a jó megoldás egyik oldalé sem, hanem a kettő együtt (a képen az *Incoming* sor van kipipálva, a két számot pedig kézzel írtuk át a *Result* részben):

```text
Console.WriteLine("Nyitva: hétfőtől vasárnapig, 7 és 19 óra között.");
```

5. Ha a fájl kész, kattints a szerkesztő jobb felső részén az ④ **Accept Merge** gombra. A szerkesztő bezárul.
6. A fájl a Git Changes ablakban átkerül a **Staged Changes** listába. Az üzenetmező **üres**: írd be, mi történt (például `Az opening-hours ág beolvasztása`). Üzenet nélkül a commit nem készül el (*Required field.*). Ha minden ütköző fájllal végeztél, kattints a **Commit Staged** gombra.
7. **Futtasd a programot**, és ha rendben van, **Push**. A Git Repository ablak sárga sávja magától nem tűnik el: a jobb szélén az **X**-szel zárhatod be.

<p class="figure"><img src="img/vs/24-merge-editor.png" style="width: 95%" alt="A Merge Editor: fent balra az Incoming, fent jobbra a Current, alul a Result rész; jobbra fent az Accept Merge gomb"></p>

**Ha inkább visszalépnél**: a Git Changes ablakban, a commit gombja mellett kattints az **Abort** gombra. Az összefésülés megszakad, és minden úgy áll vissza, ahogy előtte volt. Bármikor újrakezdheted.

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az *Accept Merge* után megnézed a Git Changes ablakot. | Az *Unmerged Changes* lista eltűnt, a fájl a *Staged Changes* alatt áll. |
| A commit után megnyitod a fájlt. | Nincs benne `<<<<<<<`, `=======` vagy `>>>>>>>` kezdetű sor. |
| Futtatod a programot. | Fordul, és a megbeszélt szöveget írja ki. |

<div class="trap">

**Tipikus hiba**: gondolkodás nélkül az egyik oldalt választod („legyen az enyém”), és ezzel **kitörlöd a csapattársad munkáját**. Ütközésnél mindig nézd meg mindkét változatot, és ha nem egyértelmű, mi maradjon, **kérdezd meg azt, aki a másikat írta**. Az ütközés feloldása megbeszélés, nem verseny.

</div>

<div class="trap">

**Tipikus hiba**: az ütközést nem oldod fel, hanem a fájlt úgy commitolod, ahogy van. Az ütköző fájlba a Git jelölősorokat ír (`<<<<<<<`, `=======`, `>>>>>>>`), és ezekkel a program nem fordul. Ha ilyet látsz a kódban, az egy feloldatlan ütközés: töröld a jelölősorokat, és hagyd meg a jó változatot (a 8.8. rész megmutatja, mit jelentenek).

</div>

Ütközés nemcsak összefésülésnél, hanem **Pull** közben is keletkezhet, ha ketten ugyanazon az ágon dolgoztok, és ugyanazt a sort módosítottátok. A feloldása ugyanez.

<!-- pdf-page-break -->

## 8.8. Ugyanez parancsokkal

A parancsokat a projekt mappájában kell kiadnod (a terminál megnyitása: Visual Studio Code-ban 4.1., Visual Studióban 6.1. rész). A példa a `BookShopCLI` repó, az alapága `main`.

### Ág létrehozása és váltás

Először állj az alapágra, és hozd le a legfrissebb állapotot. Utána jöhet az új ág:

```text
PS …\BookShopCLI> git switch main
PS …\BookShopCLI> git pull
Already up to date.
PS …\BookShopCLI> git switch -c welcome-text
Switched to a new branch 'welcome-text'
PS …\BookShopCLI> git branch
  main
* welcome-text
```

| parancs | mit csinál? |
|---|---|
| `git branch` | Kilistázza a helyi ágakat. A csillag azt jelöli, amelyiken állsz. |
| `git switch -c <ág>` | Létrehoz egy új ágat a jelenlegi állapotból, és átvált rá (`-c`: create). Régebbi alakja: `git checkout -b <ág>`. |
| `git switch <ág>` | Átvált egy meglévő ágra. Régebbi alakja: `git checkout <ág>`. |
| `git branch <ág>` | Létrehoz egy új ágat, de **nem** vált át rá. |
| `git branch -a` | A GitHubon lévő ágakat is kilistázza (`remotes/origin/…`). |

A `git checkout` a váltás eredeti parancsa: a legtöbb leírásban, tananyagban és vizsgakérdésben ma is ezzel találkozol, ezért ezt is ismerned kell. A `git switch` újabb, és csak az ágak közötti váltásra való; a két alak ugyanazt csinálja, bármelyiket használhatod:

```text
PS …\BookShopCLI> git checkout -b welcome-text
Switched to a new branch 'welcome-text'
PS …\BookShopCLI> git checkout main
Switched to branch 'main'
```

### Munka az ágon, az ág feltöltése

Az ágon a szokott módon dolgozol (4.6. vagy 6.6. rész). A példában a `Program.cs` végére került egy új sor:

```text
PS …\BookShopCLI> git status
On branch welcome-text
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   Program.cs

no changes added to commit (use "git add" and/or "git commit -a")
PS …\BookShopCLI> git add .
PS …\BookShopCLI> git commit -m "Üdvözlő szöveg"
[welcome-text f6e16be] Üdvözlő szöveg
 1 file changed, 1 insertion(+)
```

A `git status` első sora megmondja, melyik ágon állsz (`On branch welcome-text`), a commit válasza pedig azt, melyik ágra került a commit.

Az új ág a GitHubon még nem létezik, ezért a sima `git push` megáll:

```text
PS …\BookShopCLI> git push
fatal: The current branch welcome-text has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin welcome-text

To have this happen automatically for branches without a tracking
upstream, see 'push.autoSetupRemote' in 'git help config'.
```

A Git megmondja, mi a teendő: az ág **első** feltöltésénél meg kell adni, hová menjen. A `-u` a `--set-upstream` rövid alakja:

```text
PS …\BookShopCLI> git push -u origin welcome-text
remote:
remote: Create a pull request for 'welcome-text' on GitHub by visiting:
remote:      https://github.com/<felhasználónév>/BookShopCLI/pull/new/welcome-text
remote:
To https://github.com/<felhasználónév>/BookShopCLI.git
 * [new branch]      welcome-text -> welcome-text
branch 'welcome-text' set up to track 'origin/welcome-text'.
```

Ezután ezen az ágon is elég a `git push`. A `remote:` kezdetű sorokat a GitHub küldi: egy linket ajánl, amelyen pull requestet nyithatsz (8.6. rész). Ezzel most nincs teendőd.

```text
PS …\BookShopCLI> git branch -a
  main
* welcome-text
  remotes/origin/main
  remotes/origin/welcome-text
```

### Összefésülés

A kész ágat az alapágba olvasztod: **átváltasz az alapágra**, lehozod a többiek munkáját, és utána fésülsz.

```text
PS …\BookShopCLI> git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
PS …\BookShopCLI> git pull
Already up to date.
PS …\BookShopCLI> git merge welcome-text
Updating dda222b..f6e16be
Fast-forward
 Program.cs | 1 +
 1 file changed, 1 insertion(+)
PS …\BookShopCLI> git push
To https://github.com/<felhasználónév>/BookShopCLI.git
   dda222b..f6e16be  main -> main
```

A `git merge <ág>` a megnevezett ágat fésüli bele **abba az ágba, amelyiken állsz**. A *Fast-forward* azt jelenti, hogy az alapágon közben nem történt semmi, ezért a Git egyszerűen előretolta az új commitokig. Ha közben az alapágra is került commit, a Git egy külön összefésülő commitot készít, és ezt írja ki: *Merge made by the 'ort' strategy.*

<div class="trap">

**Tipikus hiba**: az összefésülésnél a terminálban megnyílik egy **szövegszerkesztő**, és nem tudsz kilépni belőle. A Git az összefésülő commit üzenetét kéri, és előre ki is töltötte. Hogy melyik szerkesztő nyílik meg, az a Git telepítésekor választott beállítástól függ. Ha a Visual Studio Code egy füle nyílik meg (`MERGE_MSG`), mentsd el, és zárd be a fület. Ha a szerkesztő a Vim (a terminálban marad, az ablak alján a fájl neve áll, és a begépelt betűk nem jelennek meg), nyomd meg az **Esc** billentyűt, írd be: `:wq`, majd nyomj **Enter**t: ez elmenti az üzenetet, és kilép. Az **Esc** akkor kell, ha közben már gépeltél: nélküle a `:wq` is az üzenet szövegébe kerül. Elkerülheted, ha a parancs végére odaírod: `git merge welcome-text --no-edit`.

</div>

A beolvasztott ágat törölheted, a gépedről és a GitHubról is:

```text
PS …\BookShopCLI> git branch -d welcome-text
Deleted branch welcome-text (was f6e16be).
PS …\BookShopCLI> git push origin --delete welcome-text
To https://github.com/<felhasználónév>/BookShopCLI.git
 - [deleted]         welcome-text
```

### Frissítés: fetch és pull

Egy másik feladathoz új ágat nyitottál (`opening-hours`), átírtad benne a nyitvatartás sorát, commitoltad és feltöltötted. Közben a csapattársad munkája bekerült az alapágba. A `git fetch` megmutatja, hogy van újdonság, de a fájljaidhoz nem nyúl:

```text
PS …\BookShopCLI> git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
PS …\BookShopCLI> git fetch
From https://github.com/<felhasználónév>/BookShopCLI
   f6e16be..7c7e866  main       -> origin/main
PS …\BookShopCLI> git status
On branch main
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)

nothing to commit, working tree clean
```

A *Your branch is behind 'origin/main' by 1 commit* azt jelenti: a GitHubon egy olyan commit van, amely nálad még nincs meg. A `git pull` hozza le:

```text
PS …\BookShopCLI> git pull
Updating f6e16be..7c7e866
Fast-forward
 Program.cs | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
PS …\BookShopCLI> git log --oneline -3
7c7e866 Korábbi nyitás és zárás
f6e16be Üdvözlő szöveg
dda222b Adatfájl és feladatleírás
```

**A csapattársad ága.** Ha a csapattársad által feltöltött ágat szeretnéd kipróbálni: `git fetch`, utána `git switch <az ág neve>`. A Git létrehozza a helyi párját, és átvált rá.

### Ütközés és a feloldása

A csapattársad ugyanazt a sort írta át, amelyiket te az `opening-hours` ágon. Az összefésülés megáll:

```text
PS …\BookShopCLI> git merge opening-hours
Auto-merging Program.cs
CONFLICT (content): Merge conflict in Program.cs
Automatic merge failed; fix conflicts and then commit the result.
PS …\BookShopCLI> git status
On branch main
Your branch is up to date with 'origin/main'.

You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both modified:   Program.cs

no changes added to commit (use "git add" and/or "git commit -a")
```

A `git status` megmondja, melyik fájl ütközik (*both modified*), és azt is, mi a teendő. Nyisd meg a fájlt a szerkesztőben. A Git az ütköző részt jelölősorok közé tette:

```text
Console.WriteLine("Könyvesbolt");
Console.WriteLine("===========");
<<<<<<< HEAD
Console.WriteLine("Nyitva: hétfőtől péntekig, 8 és 16 óra között.");
=======
Console.WriteLine("Nyitva: hétfőtől szombatig, 9 és 17 óra között.");
>>>>>>> opening-hours
Console.WriteLine("Üdvözlünk a boltban!");
```

| jelölés | mit jelent? |
|---|---|
| `<<<<<<< HEAD` és `=======` között | Az a változat, amelyik azon az ágon van, ahol állsz (itt: `main`, a csapattársad sora). |
| `=======` és `>>>>>>> opening-hours` között | Az a változat, amelyik a beolvasztott ágról jön (a te sorod). |

A feloldás **kézi szerkesztés**: írd át a részt arra, aminek maradnia kell, és **töröld ki mind a három jelölősort**. A példában mindkét módosításra szükség van (szombati nyitvatartás, korábbi nyitás és zárás):

```text
Console.WriteLine("Könyvesbolt");
Console.WriteLine("===========");
Console.WriteLine("Nyitva: hétfőtől szombatig, 8 és 16 óra között.");
Console.WriteLine("Üdvözlünk a boltban!");
```

Mentsd el a fájlt, próbáld ki a programot, majd jelezd a Gitnek, hogy az ütközést feloldottad (`git add`), és zárd le az összefésülést egy committal:

```text
PS …\BookShopCLI> git add Program.cs
PS …\BookShopCLI> git status
On branch main
Your branch is up to date with 'origin/main'.

All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
        modified:   Program.cs

PS …\BookShopCLI> git commit -m "Összefésülés: opening-hours"
[main de65bf9] Összefésülés: opening-hours
PS …\BookShopCLI> git push
To https://github.com/<felhasználónév>/BookShopCLI.git
   7c7e866..de65bf9  main -> main
```

Az ágak történetét a `git log` rajzolja ki. A bal szélen látszik, hol ágazott el és hol futott össze a két ág. (Ha a lista alatt **(END)** áll, és a prompt nem jön vissza: a Git lapozójában vagy, a **q** betűvel lépsz ki.)

```text
PS …\BookShopCLI> git log --oneline --graph
*   de65bf9 Összefésülés: opening-hours
|\
| * 60639e3 Szombati nyitvatartás
* | 7c7e866 Korábbi nyitás és zárás
|/
* f6e16be Üdvözlő szöveg
* dda222b Adatfájl és feladatleírás
* 4c995f5 Első változat
```

**Ha inkább visszalépnél**: amíg nem commitoltál, az összefésülést bármikor megszakíthatod. Minden úgy áll vissza, ahogy a `git merge` előtt volt:

```text
PS …\BookShopCLI> git merge --abort
```

### Az alapág beolvasztása a saját ágadba

Ha hosszabb ideig dolgozol egy ágon, időnként vedd át a többiek munkáját az alapágból. Így az ütközéseket a saját ágadon oldod fel, nem a közösön:

```text
PS …\BookShopCLI> git switch main
PS …\BookShopCLI> git pull
PS …\BookShopCLI> git switch opening-hours
PS …\BookShopCLI> git merge main
```

## 8.9. A csoportmunka menete

Egy feladat az elejétől a végéig, akár a Visual Studio felületén, akár parancsokkal dolgozol:

```text
1. alapágra váltás, Pull                friss kiindulás
2. új ág a feladatnak                   például: opening-hours
3. munka, commit, push                  akár naponta többször
4. alapágra váltás, Pull                a többiek munkája
5. a saját ág beolvasztása (merge)      ütközésnél: 8.7. vagy 8.8. rész
6. a program kipróbálása, Push          az alapágon mindig futó változat van
7. az ág törlése                        a következő feladathoz új ág
```

Ha a csapatban egymás munkáját is átnézitek, a 4–6. lépés helyére pull request kerül: 10. fejezet.

Néhány szabály, amely a legtöbb bajt megelőzi:

- **Egy ág, egy feladat.** Ha kész, olvaszd be, és a következő feladathoz nyiss újat. A hetekig élő ágból lesz a legtöbb ütközés.
- **Kis lépések, gyakori commit.** Egy commit egy értelmes lépés legyen, olyan üzenettel, amelyből a csapattársad is érti, mi történt.
- **Minden munkamenet elején Pull.** Minél régebbi állapotból dolgozol, annál több az ütközés.
- **Az alapágon mindig forduló, futó program van.** Félkész munka a saját ágadon marad.
- **Beolvasztás előtt próbáld ki a programot,** utána is. Az, hogy a Git ütközés nélkül összefésülte, még nem jelenti, hogy a program jó.
- **A `bin` és az `obj` mappa ne legyen a repóban** (`.gitignore`, 5.7. és 6.8. rész). Ezek minden fordításnál megváltoznak, és ha a repóban vannak, minden összefésülésnél ütköznek. Python-projektnél ugyanez igaz a `__pycache__` mappára (3.7. rész).
- **Ütközésnél beszéljetek.** Az tudja, mi a jó megoldás, aki a másik változatot írta.

## 8.10. Hibakereső

| Mit látsz? | Mi az oka? | Mit tegyél? |
|---|---|---|
| Eltűntek a fájljaid vagy a módosításaid. | Másik ágon állsz, mint amelyiken dolgoztál. | Nézd meg az ág nevét (Git Changes teteje, illetve `git branch`), és válts vissza. |
| Ágváltáskor a Visual Studio **Checkout '…'** ablaka kérdez (*You have 1 uncommitted file.*), vagy a terminál ezt írja: `error: Your local changes to the following files would be overwritten by checkout` | Nem commitolt módosításod van. | **Cancel**; előbb commitolj a jelenlegi ágon, utána válts (8.3. rész). |
| A Visual Studióban a commit gombja szürke, fölötte: *Merge in progress with conflicts*. | Félbemaradt összefésülés: feloldatlan ütközés van. | Oldd fel (8.7. rész), vagy lépj vissza az **Abort** gombbal. |
| *Required field.* a Git Changes üzenetmezőjénél. | Üzenet nélkül próbáltál commitolni (az ütközés feloldása után a mező üres). | Írj üzenetet, utána **Commit Staged**. |
| `fatal: The current branch … has no upstream branch.` | Az ág a GitHubon még nem létezik. | `git push -u origin <ág>` (8.8. rész). |
| A csapattársad ága nem látszik nálad. | A géped még nem kérdezte le a GitHubot. | **Fetch**, illetve `git fetch`; utána `git branch -a`. |
| `merge: … - not something we can merge` | Elgépelted az ág nevét, vagy az ág csak a GitHubon van meg. | `git fetch`, majd `git branch -a`: nézd meg a pontos nevet. |
| `fatal: invalid reference: …` | Nincs ilyen nevű ág. | `git branch -a`; új ághoz `git switch -c <ág>` kell. |
| `Already up to date.` az összefésülésnél, pedig változást vártál. | Rossz ágon állsz, vagy a beolvasztandó ágon nincs új commit (nem commitoltál rajta, vagy nem hoztad le). | `git branch`, `git log --oneline --graph --all`. |
| `CONFLICT (content): Merge conflict in …`, illetve *Unmerged Changes* lista a Git Changes ablakban. | Ugyanazt a sort két ágon kétféleképpen módosították. | Oldd fel: 8.7. rész (Visual Studio) vagy 8.8. rész (terminál). |
| A program nem fordul, a kódban `<<<<<<<`, `=======`, `>>>>>>>` sorok vannak. | Feloldatlan ütközés maradt a fájlban. | Szerkeszd a fájlt: maradjon a jó változat, a jelölősorokat töröld; utána commit. |
| A lista alatt `(END)` vagy `:` áll, és a terminál nem fogad parancsot. | Nyitva van a Git lapozója (`git log`, `git branch -a` után). | Nyomd meg a **q** betűt. |
| `error: the branch '…' is not fully merged.` | Olyan ágat törölnél, amelynek a commitjai még nincsenek beolvasztva. | Előbb olvaszd be. Ha biztosan nem kell a munka: `git branch -D <ág>`. |
| `! [rejected] … (fetch first)` a pushnál. | A GitHubon van olyan commit, amely nálad nincs (a csapattársad közben feltöltött). | Pull, utána Push. |
| `fatal: Need to specify how to reconcile divergent branches.` | Neked is van fel nem töltött commitod, és a GitHubon is van új: a `git pull` nem tudja, hogyan fésülje össze. | `git pull --no-rebase --no-edit`. Egyszer s mindenkorra: `git config --global pull.rebase false`; ezután a sima `git pull` is összefésül, de az üzenethez szövegszerkesztőt nyithat (8.8. rész). |
| A GitHubon az alapág nem változott, pedig összefésültél. | Az összefésülés csak a gépeden készült el. | Push az alapágon. |
| A csapattársad nem tud feltölteni: 403-as hiba, `Permission … denied`. | Nem közreműködő a repóban, vagy még nem fogadta el a meghívót. | 7.2. rész; a meghívó elfogadása (8.2. rész). |

## 8.11. Parancsok egy helyen

| mikor? | parancs |
|---|---|
| **melyik ágon állok?** | `git branch` (a csillag jelöli), `git status` (első sor) |
| **új feladat kezdete** | `git switch main` |
| | `git pull` |
| | `git switch -c <ág>` (régebbi alak: `git checkout -b <ág>`) |
| **munka az ágon** | `git add .` |
| | `git commit -m "mit csináltam"` |
| | `git push -u origin <ág>` (első alkalommal), utána `git push` |
| **a kész ág beolvasztása** | `git switch main` |
| | `git pull` |
| | `git merge <ág>` |
| | `git push` |
| **ütközésnél** | `git status` (melyik fájl ütközik?) |
| | a fájl szerkesztése, a jelölősorok törlése |
| | `git add <fájl>` |
| | `git commit -m "Összefésülés: <ág>"` |
| | visszalépés: `git merge --abort` |
| **váltás meglévő ágra** | `git switch <ág>` (régebbi alak: `git checkout <ág>`) |
| **a saját ág frissítése** | `git switch <ág>`, majd `git merge main` |
| **takarítás** | `git branch -d <ág>` |
| | `git push origin --delete <ág>` |
| **áttekintés** | `git branch -a`, `git fetch`, `git log --oneline --graph --all` |

# 9. fejezet: ha valami elromlott: visszaállás egy korábbi állapotra

| | |
|---|---|
| **Témakör** | Körülnézés az előtörténetben; nem commitolt módosítás eldobása; az utolsó commit javítása; feltöltött rossz commit visszavonása; visszaállás egy korábbi pontra úgy, hogy az legyen az alapág új állapota |
| **Előfeltétel** | repó néhány committal (4. vagy 6. fejezet) |
| **Időigény** | 30 perc |

A verziókezelés egyik nagy ígérete, hogy **semmi nem vész el**: ha elrontottál valamit, vissza lehet térni egy korábbi, működő állapothoz. A gyakorlatban mégis itt szokás a legtöbbet szenvedni, mert a Gitben a „visszacsinálásra” több parancs is van, és az, hogy melyik kell, attól függ, **meddig jutott el a hiba**: csak a fájlban van, már commitoltad, vagy már a GitHubra is feltöltötted.

Ez a fejezet parancsokkal dolgozik: a terminál a Visual Studio Code-ban és a Visual Studióban ugyanúgy használható (megnyitása: 4.1., illetve 6.1. rész). Ahol a Visual Studio felületén is van megfelelő menüpont, azt külön jelezzük. A példa a `BookShopCLI` repó, ott folytatjuk, ahol a 8. fejezet abbahagyta.

## 9.1. Melyik helyzetben vagy?

| Mi történt? | Mi a megoldás? | Hol találod? |
|---|---|---|
| Elrontottam egy fájlt, de **még nem commitoltam**. | A módosítás eldobása: `git restore` | 9.3. rész |
| Commitoltam, de **még nem töltöttem fel**, és rossz az üzenet, vagy kimaradt valami. | Az utolsó commit javítása | 9.4. rész |
| **Feltöltöttem** egy rossz commitot. | Visszavonás új committal: `git revert` | 9.5. rész |
| Több rossz commit is felkerült: **vissza akarok állni egy korábbi pontra**, és onnan folytatnám. | A régi állapot visszatöltése új commitként | 9.6. rész |
| Csak megnézném vagy kipróbálnám, hogyan működött régebben. | Ág nyitása a régi commitból | 9.7. rész |

<div class="decision">

**Az alapszabály**: amit már feltöltöttél a GitHubra, azt **nem törlöd ki az előtörténetből**, hanem egy **új committal javítod**. Így a csapattársaid repója, az oktatód által látott állapot és a te géped mindig összhangban marad, és a javítás maga is visszavonható. Az előtörténet átírása (9.6. rész vége) csak akkor jöhet szóba, ha egyedül dolgozol a repón, és pontosan tudod, mit csinálsz.

</div>

## 9.2. Előbb nézz körül

Mielőtt bármit visszacsinálnál, nézd meg, hol tartasz. A commitok listája:

```text
PS …\BookShopCLI> git log --oneline
de65bf9 Összefésülés: opening-hours
7c7e866 Korábbi nyitás és zárás
60639e3 Szombati nyitvatartás
f6e16be Üdvözlő szöveg
dda222b Adatfájl és feladatleírás
4c995f5 Első változat
```

Ha a lista alatt **(END)** vagy kettőspont áll, és a prompt nem jön vissza, a Git lapozójában vagy: a **q** betűvel lépsz ki. Ugyanez a `git show` és a `git diff` után is előfordul.

A lista tetején a legújabb commit áll. A sorok elején a hét jegyű kód a commit **azonosítója**: ezzel tudsz hivatkozni rá a parancsokban. (Nálad más kódok lesznek.)

Hogy egy commit mit változtatott, azt a `git show` mutatja meg:

```text
PS …\BookShopCLI> git show --stat --oneline 7c7e866
7c7e866 Korábbi nyitás és zárás
 Program.cs | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

A `git status` pedig azt mondja meg, van-e nem commitolt módosításod. A fejezet műveletei előtt mindig ezzel kezdd.

## 9.3. Nem commitolt módosítás eldobása

Belejavítottál a `Program.cs`-be, és elrontottad: kitöröltél egy sort, egy másikat elírtál. Még nem commitoltál. A `git diff` megmutatja, mi változott a legutóbbi commit óta:

```text
PS …\BookShopCLI> git diff
diff --git a/Program.cs b/Program.cs
index 061b4c2..ce6d0fb 100644
--- a/Program.cs
+++ b/Program.cs
@@ -1,4 +1,3 @@
-Console.WriteLine("Könyvesbolt");
+Console.WriteLine("Könyvesbol");
 Console.WriteLine("===========");
 Console.WriteLine("Nyitva: hétfőtől szombatig, 8 és 16 óra között.");
-Console.WriteLine("Üdvözlünk a boltban!");
```

A `-` jellel kezdődő sorok a legutóbbi commitban még megvoltak, a `+` jelűek az újak. Itt egy sor megváltozott (a régi `-`, az új `+` jellel látszik), egy pedig eltűnt.

Ha a módosításra nincs szükséged, a `git restore` visszaállítja a fájlt a legutóbbi commit állapotára:

```text
PS …\BookShopCLI> git restore Program.cs
PS …\BookShopCLI> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

A parancs nem ír ki semmit; az eredményt a `git status` mutatja. Ha **minden** módosított fájlt vissza akarsz állítani: `git restore .` (a pont itt is azt jelenti: minden, ami ebben a mappában és alatta van).

**A Visual Studióban**: a Git Changes ablak *Changes* listájában kattints jobb gombbal a fájlra, és válaszd az **Undo Changes** pontot (ugyanezt teszi a fájl sorában megjelenő, visszakanyarodó nyíl ikon). A Visual Studio megerősítést kér: *Are you sure you want to undo your pending changes to these 1 item(s)?* A **Yes** gomb után a fájl a legutóbbi commit állapotára áll vissza, és eltűnik a *Changes* listából.

<p class="figure"><img src="img/vs/26-undo-changes.png" style="width: 38%" alt="A Git Changes ablakban a fájl jobb gombos menüje az Undo Changes ponttal"></p>

<div class="trap">

**Tipikus hiba**: a `git restore` (vagy az *Undo Changes*) után keresed a módosításaidat. Ez az egyetlen művelet ebben a fejezetben, amely **végleg töröl**: a nem commitolt módosítást a Git sehol nem őrzi, nincs „kuka”. Mielőtt kiadod, nézd meg a `git diff` kimenetét, hogy biztosan nem kell-e belőle semmi.

</div>

A `git restore` csak azokhoz a fájlokhoz nyúl, amelyeket a Git már követ. Az újonnan létrehozott, még soha nem commitolt fájlok megmaradnak: ha nem kellenek, kézzel töröld őket.

## 9.4. Az utolsó commit javítása, amíg nincs feltöltve

Commitoltál, de még nem volt push. A `git status` ezt így jelzi:

```text
PS …\BookShopCLI> git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
```

Amíg ezt látod (*ahead of … by 1 commit*), a commit csak a gépeden van meg, ezért szabadon javíthatod.

**Rossz az üzenet.** Az `--amend` kapcsoló az utolsó commitot cseréli le egy javítottra:

```text
PS …\BookShopCLI> git commit --amend -m "Üdvözlő szöveg átírása"
[main b0be55b] Üdvözlő szöveg átírása
 Date: Wed Dec 16 18:17:15 2026 +0100
 1 file changed, 1 insertion(+), 1 deletion(-)
```

Ha egy fájl maradt ki a commitból: előbb `git add <fájl>`, utána ugyanez a parancs.

**Az egész commitot visszacsinálnád**, de a módosításaidat megtartanád:

```text
PS …\BookShopCLI> git reset --soft HEAD~1
PS …\BookShopCLI> git status
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        modified:   Program.cs
```

A `HEAD~1` jelentése: „az utolsó előtti commit”. A `--soft` miatt a fájljaid érintetlenek maradnak, csak a commit szűnik meg: javíthatsz rajtuk, és újra commitolhatsz.

<div class="trap">

**Tipikus hiba**: olyan commitot javítasz így, amelyet **már feltöltöttél**. Az `--amend` és a `reset` a gépeden átírja az előtörténetet, a GitHubon viszont a régi marad: a kettő szétválik, és a következő push elakad. A feltöltött commitot a 9.5. rész módszerével javítsd.

</div>

## 9.5. Egy feltöltött rossz commit visszavonása

Két commit is felkerült a GitHubra, amelynek nem kellett volna:

```text
PS …\BookShopCLI> git log --oneline -4
21ea18b Könyvlista rövidítése
a1c41cc Akciós ajánlat
de65bf9 Összefésülés: opening-hours
7c7e866 Korábbi nyitás és zárás
```

A legutóbbi (`21ea18b`) kitörölt két sort az adatfájlból. A `git revert` egy **új commitot** készít, amely pontosan az ellenkezőjét csinálja annak, amit a megnevezett commit tett:

```text
PS …\BookShopCLI> git revert 21ea18b --no-edit
[main 953532e] Revert "Könyvlista rövidítése"
 Date: Wed Dec 16 18:17:21 2026 +0100
 2 files changed, 3 insertions(+), 1 deletion(-)
PS …\BookShopCLI> git push
To https://github.com/<felhasználónév>/BookShopCLI.git
   21ea18b..953532e  main -> main
PS …\BookShopCLI> git log --oneline -4
953532e Revert "Könyvlista rövidítése"
21ea18b Könyvlista rövidítése
a1c41cc Akciós ajánlat
de65bf9 Összefésülés: opening-hours
```

A rossz commit **benne marad** az előtörténetben, fölötte pedig ott a visszavonása. Ez így jó: látszik, mi történt, a csapattársaidnak elég egy `git pull`, és nincs szükség semmilyen kényszerítésre. A `--no-edit` kapcsoló miatt a Git nem nyit szövegszerkesztőt az üzenethez, hanem a szokásos *Revert "…"* szöveget használja.

**A Visual Studióban**: válaszd a **Git → View Branch History** menüpontot, a commitok listájában kattints jobb gombbal a rossz commitra, majd válaszd a **Revert** pontot.

<p class="figure"><img src="img/vs/27-history-commit-menu.png" style="width: 60%" alt="Az ág előtörténete a Git Repository ablakban: a legfelső commit jobb gombos menüje a Revert ponttal"></p>

A Visual Studio megerősítést kér (*Are you sure you want to revert commit …?*). A **Yes** gomb után magától elkészíti a visszavonó commitot, üzenetet nem kér: az ablak tetején kék sáv jelzi (*Revert completed and committed …*), a lista tetején pedig megjelenik a *Revert "…"* commit. Ez még csak a gépeden van meg (*1 Outgoing*): a **Push** tölti fel.

<p class="figure"><img src="img/vs/28-revert-done.png" style="width: 95%" alt="A Git Repository ablak a visszavonás után: kék sáv, a lista tetején a Revert commit, egy kimenő committal"></p>

A `git revert` akkor kényelmes, ha **egy-két** commitot kell visszavonni. Ha több rossz commit gyűlt össze, vagy összefésülő commit is van közöttük, egyszerűbb a következő rész módszere.

## 9.6. Vissza egy korábbi pontra: az legyen az új állapot

A helyzet: az alapágra több rossz commit került, a program nem fordul, és a legegyszerűbb az lenne, ha minden **úgy állna, mint egy korábbi, működő commitnál**. A példában az utolsó jó állapot a `de65bf9`.

A megoldás lényege: a régi állapotot nem „visszatekered”, hanem **új commitként a történet tetejére teszed**. Előtte legyen tiszta a munkakönyvtárad (`git status`: *nothing to commit*).

```text
PS …\BookShopCLI> git restore --source de65bf9 --staged --worktree .
PS …\BookShopCLI> git status
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        deleted:    Discount.cs
        modified:   Program.cs
```

| a parancs része | mit jelent? |
|---|---|
| `--source de65bf9` | Ebből a commitból vegye a fájlokat. |
| `--staged --worktree` | A fájlokat a mappádban is visszaállítja, és rögtön ki is jelöli őket a következő commithoz. |
| `.` | A repó minden fájljára vonatkozik (a repó gyökerében add ki). |

A `git status` megmutatja, mi fog történni: a `Program.cs` visszakapja a régi tartalmát, a `Discount.cs` pedig törlődik, mert a `de65bf9` commitban még nem létezett. Most már csak commitolni és feltölteni kell:

```text
PS …\BookShopCLI> git commit -m "Visszaállás a de65bf9 állapotra"
[main f8cc494] Visszaállás a de65bf9 állapotra
 2 files changed, 4 deletions(-)
 delete mode 100644 Discount.cs
PS …\BookShopCLI> git diff de65bf9 HEAD
PS …\BookShopCLI> git push
To https://github.com/<felhasználónév>/BookShopCLI.git
   953532e..f8cc494  main -> main
```

A `git diff de65bf9 HEAD` az ellenőrzés: a két állapot különbségét írná ki, és mivel **semmit nem ír ki**, a mostani állapot pontosan megegyezik a régivel.

```text
PS …\BookShopCLI> git log --oneline -6
f8cc494 Visszaállás a de65bf9 állapotra
953532e Revert "Könyvlista rövidítése"
21ea18b Könyvlista rövidítése
a1c41cc Akciós ajánlat
de65bf9 Összefésülés: opening-hours
7c7e866 Korábbi nyitás és zárás
```

Az alapág teteje mostantól a régi, működő állapot, innen folytathatod a munkát. A rossz commitok megmaradtak az előtörténetben (ha mégis kellene belőlük valami, elő lehet venni), a feltöltéshez nem kellett semmit kényszeríteni, és a csapattársaidnak elég egy `git pull`.

### A másik út, és miért szokás elakadni vele

Sok leírás ezt a helyzetet a `git reset --hard` paranccsal oldja meg. Ez a gépeden tényleg „visszatekeri” az ágat: a későbbi commitok eltűnnek belőle.

```text
PS …\BookShopCLI> git reset --hard de65bf9
HEAD is now at de65bf9 Összefésülés: opening-hours
PS …\BookShopCLI> git status
On branch main
Your branch is behind 'origin/main' by 3 commits, and can be fast-forwarded.
  (use "git pull" to update your local branch)

nothing to commit, working tree clean
```

(A Visual Studióban ugyanezt a commit jobb gombos menüjének **Reset → Delete Changes (--hard)** pontja csinálja, ugyanezzel a következménnyel.)

A gond az, hogy a GitHubon a rossz commitok **ott maradtak**. A push ezért elakad:

```text
PS …\BookShopCLI> git push
To https://github.com/<felhasználónév>/BookShopCLI.git
 ! [rejected]        main -> main (non-fast-forward)
error: failed to push some refs to 'https://github.com/<felhasználónév>/BookShopCLI.git'
hint: Updates were rejected because the tip of your current branch is behind
hint: its remote counterpart. If you want to integrate the remote changes,
hint: use 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

A Git azt javasolja, hogy előbb `git pull`. Csakhogy a pull **pontosan azokat a commitokat hozza vissza**, amelyektől meg akartál szabadulni:

```text
PS …\BookShopCLI> git pull
Updating de65bf9..953532e
Fast-forward
 Discount.cs | 3 +++
 Program.cs  | 1 +
 2 files changed, 4 insertions(+)
 create mode 100644 Discount.cs
```

Ez az a kör, amelyben órákig lehet forogni: reset, elutasított push, pull, és minden ott van, ahol volt. Ezen az úton csak a **kényszerített feltöltés** vezet ki, amely a GitHubon is felülírja az ágat:

```text
PS …\BookShopCLI> git reset --hard de65bf9
HEAD is now at de65bf9 Összefésülés: opening-hours
PS …\BookShopCLI> git push --force-with-lease
To https://github.com/<felhasználónév>/BookShopCLI.git
 + 953532e...de65bf9 main -> main (forced update)
```

<div class="trap">

**Tipikus hiba**: a `git reset --hard` és a kényszerített feltöltés használata közös repón. Három veszélye van. A `--hard` a **nem commitolt módosításaidat is törli**, visszahozhatatlanul. A kényszerített feltöltés a GitHubról **kitörli a commitokat**: ha a csapattársad közben feltöltött valamit, az is elveszhet, és akinél a régi állapot megvan, annak a repója szétválik a közöstől. Végül a GitHubon az alapág védett is lehet, és akkor a kényszerítést elutasítja. Ezt az utat csak akkor válaszd, ha **egyedül** dolgozol a repón; minden más esetben a fejezet elején leírt módszert használd, az ugyanoda vezet kockázat nélkül.

</div>

## 9.7. Csak megnézném, hogyan működött régebben

Ha egy régi állapotot csak megnéznél vagy kipróbálnál, nyiss belőle egy **ágat**. A `git switch -c` második paramétere az a commit, amelyből az új ág indul:

```text
PS …\BookShopCLI> git switch -c old-state f6e16be
Switched to a new branch 'old-state'
```

A mappádban most a `f6e16be` commit állapota van: megnyithatod, futtathatod. Az alapág közben érintetlen. Ha végeztél, válts vissza, és töröld az ágat:

```text
PS …\BookShopCLI> git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
PS …\BookShopCLI> git branch -d old-state
Deleted branch old-state (was f6e16be).
```

**A Visual Studióban**: **Git → View Branch History**, jobb gombbal a commitra, majd **New Branch…**.

<div class="trap">

**Tipikus hiba**: ág nélkül lépsz vissza egy régi commitra (`git checkout f6e16be`; a Visual Studióban a commit menüjének **Checkout (--detach)** pontja), és a Git ezt írja: *You are in 'detached HEAD' state.* Ez azt jelenti, hogy nem állsz egyik ágon sem: amit ilyenkor commitolsz, az egyik ághoz sem tartozik, és váltás után nehéz megtalálni. Ha csak nézelődtél, lépj vissza: `git switch main`. Ha közben dolgoztál is, előbb mentsd ágba: `git switch -c <új ág neve>`.

</div>

## 9.8. Hibakereső

| Mit látsz? | Mi az oka? | Mit tegyél? |
|---|---|---|
| A lista alatt `(END)` vagy `:` áll, és a terminál nem fogad parancsot. | Nyitva van a Git lapozója (`git log`, `git diff`, `git show` után). | Nyomd meg a **q** betűt. |
| `error: pathspec '…' did not match any file(s) known to git` | Elgépelted a fájl nevét, vagy rossz mappában állsz. | `git status`: onnan másold ki a fájl pontos nevét. |
| A `git restore` után is megvan egy fájl, amelyet el akartál tüntetni. | Új fájl, amelyet a Git még nem követ. | Töröld kézzel. |
| `! [rejected] main -> main (non-fast-forward)` … *the tip of your current branch is behind* | A gépeden visszaléptél (`reset`), de a GitHubon ott vannak a későbbi commitok. | Ne kényszerítsd: `git pull`, majd a 9.6. rész módszere. |
| A `git pull` visszahozta a rossz commitokat. | A visszalépés csak a gépeden történt meg. | 9.6. rész: a régi állapot új commitként. |
| `You are in 'detached HEAD' state.` | Ág nélkül léptél vissza egy régi commitra. | `git switch main`; ha dolgoztál is: előbb `git switch -c <ág>` (9.7. rész). |
| `error: commit … is a merge but no -m option was given.` | Összefésülő commitot próbáltál a `git revert` paranccsal visszavonni. | Használd helyette a 9.6. rész módszerét. |
| A `git revert` ütközést jelez (`CONFLICT`). | Egy későbbi commit ugyanazokat a sorokat módosította. | `git revert --abort`, és a 9.6. rész módszere; vagy az ütközés feloldása (8.8. rész). |
| Visszaállítottál mindent, de a GitHubon még a rossz állapot látszik. | A javító commit csak a gépeden van. | `git push`. |

## 9.9. Parancsok egy helyen

| mikor? | parancs |
|---|---|
| **körülnézés** | `git status`, `git log --oneline`, `git diff`, `git show --stat <commit>` |
| **nem commitolt módosítás eldobása** | `git restore <fájl>` vagy `git restore .` |
| **az utolsó, még fel nem töltött commit** | üzenet javítása: `git commit --amend -m "új üzenet"` |
| | visszacsinálás, a módosítások megtartásával: `git reset --soft HEAD~1` |
| **egy feltöltött commit visszavonása** | `git revert <commit> --no-edit` |
| | `git push` |
| **vissza egy korábbi állapotra** | `git restore --source <commit> --staged --worktree .` |
| | `git commit -m "Visszaállás a <commit> állapotra"` |
| | `git push` |
| **régi állapot megnézése** | `git switch -c <ág> <commit>`, a végén `git switch main` és `git branch -d <ág>` |

# 10. fejezet: csapatmunka a GitHubon: issue, pull request, kódátnézés

| | |
|---|---|
| **Témakör** | Feladatok nyilvántartása (issue), feladattábla (Projects), pull request nyitása, kódátnézés, javítás az átnézés után, ütközés a pull requestben, beolvasztás és takarítás |
| **Előfeltétel** | közös repó közreműködőkkel (8.2. rész); saját ág létrehozása és feltöltése (8.3–8.4. vagy 8.8. rész) |
| **Időigény** | első alkalommal, két emberrel 60 perc |

A 8. fejezetben a kész ágat te magad olvasztottad be az alapágba. Ez működik, de két dolog hiányzik belőle: **senki nem nézte meg a kódodat**, mielőtt a közös változatba került, és **sehol nem látszik, ki min dolgozik**. A GitHub weboldala mindkettőre ad eszközt.

A fejezethez **legalább ketten** kelletek: aki a kódot írja, és aki átnézi. A példában Anna írja, Bence nézi át. A repó a 8.8. rész `BookShopCLI` projektje, az alapága `main`; időközben egy könyvlistát is kiír, a feladat pedig egy új keresés. A böngészős lépések Visual Studio és Visual Studio Code mellett is ugyanazok. A weboldal lépései a GitHub leírása alapján készültek, ezért egy-egy felirat nálad eltérhet.

## 10.1. Az egész folyamat egyben

```text
issue             mit kell megcsinálni, és ki csinálja?
  ↓
saját ág          munka, commit, push
  ↓
pull request      „kész, nézzétek meg!”
  ↓
kódátnézés        megjegyzések → javítás → jóváhagyás
  ↓
beolvasztás       a munka bekerül az alapágba, az issue lezárul
```

| fogalom | mit jelent |
|---|---|
| **issue** | Bejegyzés a repó oldalán egy feladatról, hibáról vagy ötletről. Van száma (`#1`), címe, felelőse, és hozzá lehet szólni. |
| **pull request** (röviden **PR**) | Beolvasztási kérelem: „ezt az ágat szeretném az alapágba tenni”. Megmutatja az összes változást, és ott folyik róla a megbeszélés. |
| **kódátnézés** (code review) | Egy csapattárs elolvassa a változtatást, kérdez, javítást kér vagy jóváhagyja. |
| **feladattábla** (Projects) | Az issue-k oszlopokban, állapot szerint: vár, készül, kész. |

Az issue-k és a pull requestek **közös számozást** kapnak: ha az első issue a `#1`, az utána nyitott pull request a `#2`.

## 10.2. Feladat felvétele: issue

1. A repó főoldalán kattints az **Issues** fülre, majd a **New issue** gombra.
2. Írj **címet**, amelyből a feladat a többi nélkül is érthető: `Keresés szerző szerint`.
3. A leírásba az kerüljön, amiből a csapattársad kérdés nélkül el tudja kezdeni a munkát:

```text
A felhasználó beír egy szerzőt, a program kiírja a szerző könyveit.

Akkor kész, ha:
- [ ] a találatoknál a cím és az ár látszik
- [ ] kis- és nagybetűvel írva is megtalálja a szerzőt
- [ ] a teljes könyvlista továbbra is megjelenik
```

4. Jobb oldalon az **Assignees** résznél válaszd ki a felelőst. A **Labels** résznél címkét is adhatsz (`bug`: hiba, `enhancement`: új funkció).
5. Kattints a **Submit new issue** gombra (egyes változatokban **Create**).

A `- [ ]` kezdetű sorokból kipipálható négyzet lesz. Az „akkor kész, ha” lista a fejezet legfontosabb apró szokása: enélkül a „kész” mindenkinek mást jelent.

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod az **Issues** fület. | A feladat a listában áll, mellette a száma (`#1`) és a felelős profilképe. |
| A csapattársad megnyitja ugyanezt. | Ő is látja, és hozzá tud szólni. |

<div class="trap">

**Tipikus hiba**: túl nagy feladat. A „Backend elkészítése” hetekig nyitva marad, és nem derül ki belőle, hol tartotok. Akkor jó a méret, ha egy ember egy-két alkalommal be tudja fejezni.

</div>

<div class="decision">

**Hibát is issue-ba írj**, ne üzenetbe. Három dolog kell bele: mit csináltál, mit vártál, és mi történt helyette. Az üzenet két nap múlva elvész a beszélgetésben, az issue nyitva marad, amíg valaki le nem zárja.

</div>

## 10.3. A feladattábla

Tíz-tizenöt issue fölött a lista már nem mutatja meg, hol tartotok. A tábla igen.

1. A profilképed menüjéből nyisd meg a profilodat, ott a **Projects** fület, és kattints a **New project** gombra.
2. Válaszd a **Board** (tábla) elrendezést, adj nevet a táblának, és kattints a **Create project** gombra.
3. Az oszlopok aljára (**Add item**) illeszd be egy-egy issue linkjét.
4. A táblát a csapattársaid nem látják maguktól, hiába közreműködők a repóban. Hívd meg őket: a tábla jobb felső menüjében **Settings → Manage access**, keresd meg a csapattársadat, válaszd a **Write** szerepet, majd **Invite**.

```text
Todo                      In Progress               Done
────────────────────      ────────────────────      ────────────────────
#4 Rendezés ár szerint    #1 Keresés szerző         #3 Könyvek betöltése
#5 Hibás ár kezelése         szerint (Anna)            fájlból (Bence)
```

Három szabály elég hozzá:

- **Aki elkezd egy feladatot, áthúzza** a középső oszlopba. Így nem kezdi el más is.
- **Egy embernél egyszerre egy feladat készül.** Három félkész rész semmit nem ér, egy kész rész igen.
- **A „kész” oszlopba az kerül, ami már az alapágban van.** Ami a te gépeden működik, az még készül.

A Trello ugyanezt a táblát adja a GitHubtól függetlenül. Ha a csapatotok azt szokta meg, maradhat: egy táblát használjatok, ne kettőt.

Arról, hogy hogyan tervezzetek a táblával (Scrum, Kanban, vizsgaremek ütemezése), a [Projektmunka csapatban](https://github.com/JuhaszZoltan/ProjectTeamwork2027/releases/latest) jegyzet szól.

## 10.4. Pull request nyitása

Anna az alapágból új ágat nyit:

```text
PS …\BookShopCLI> git switch main
PS …\BookShopCLI> git pull
Already up to date.
PS …\BookShopCLI> git switch -c author-search
Switched to a new branch 'author-search'
```

A könyvlista kiírása után ezt írja a programba:

```csharp
Console.Write("Szerző: ");
string author = Console.ReadLine() ?? "";

foreach (Book book in books.Where(b => b.Author == author))
{
    Console.WriteLine($"{book.Title}, {book.Price} Ft");
}
```

Kipróbálja, commitolja, és feltölti az ágat:

```text
PS …\BookShopCLI> git add .
PS …\BookShopCLI> git commit -m "Keresés szerző szerint"
[author-search 0e89260] Keresés szerző szerint
 1 file changed, 8 insertions(+)
PS …\BookShopCLI> git push -u origin author-search
To https://github.com/<felhasználónév>/BookShopCLI.git
 * [new branch]      author-search -> author-search
branch 'author-search' set up to track 'origin/author-search'.
```

A folytatás a böngészőben:

1. Nyisd meg a repó főoldalát. A fájllista fölött sárga sáv áll: kattints a **Compare & pull request** gombra. (Ha a sáv már eltűnt: **Pull requests** fül → **New pull request**, és válaszd ki az ágadat.)
2. Nézd meg a két ágat a lap tetején: **base** az, *ahová* kerül (`main`), **compare** az, *amit* beolvasztasz (`author-search`).
3. A cím mondja meg, mit tud a változtatás. A leírásba két-három mondat elég, és egy sor, amely összeköti az issue-val:

```text
A könyvlista után a program bekér egy szerzőt, és kiírja a könyveit.
Kipróbálva: Varga Judit (két könyv), Halmos Péter (egy könyv).

Closes #1
```

4. Jobb oldalon a **Reviewers** résznél válaszd ki, ki nézze át (Bence). Ingyenes fióknál, privát repóban egyetlen átnézőt jelölhetsz ki; háromfős csapatban a harmadik tagnak a leírásban szólj (`@felhasználónév`).
5. Kattints a **Create pull request** gombra.

A `Closes #1` miatt az `#1` issue a beolvasztáskor **magától lezárul**. Ez csak akkor működik, ha a pull request az alapágba megy.

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod a **Files changed** fület. | Csak az látszik, amit te változtattál: zölddel az új, pirossal a törölt sorok. |
| Megnyitod a **Commits** fület. | Az ágad commitjai állnak benne. |
| Megnézed az `#1` issue-t. | Megjelent rajta a hivatkozás a pull requestre. |

<div class="trap">

**Tipikus hiba**: a **Files changed** fülön olyan fájlok is vannak, amelyekhez nem nyúltál, vagy ott a `bin` és az `obj` mappa. Mielőtt bárkit megkérsz az átnézésre, nézd végig te magad ezt a fület. Aki háromszáz sor szemét között keresi a nyolc sorodat, az nem fogja jól átnézni.

</div>

<div class="decision">

**Jó tudni**: félkész munkára is nyithatsz pull requestet, ha tanácsot kérsz. A **Create pull request** gomb melletti nyílnál válaszd a **Create draft pull request** lehetőséget: a *Draft* felirat jelzi, hogy még nem kell beolvasztani. Ha nálad nincs ilyen lehetőség, írd a cím elejére: `[Félkész]`.

</div>

## 10.5. Kódátnézés

Most Bence következik.

1. Megnyitja a **Pull requests** fülön Anna kérését, majd a **Files changed** fület.
2. **Először kipróbálja.** Lehozza Anna ágát, és elindítja a programot:

```text
PS …\BookShopCLI> git fetch
PS …\BookShopCLI> git switch author-search
PS …\BookShopCLI> dotnet run
```

3. Ha egy sorhoz megjegyzése van, a sor fölé viszi az egeret, a kék ikonra kattint, megírja, majd **Start a review**. A megjegyzéseket ekkor még csak ő látja.
4. A végén a **Review changes** gombnál ír egy összefoglaló mondatot, és választ:

   - **Comment**: kérdezel vagy megjegyzed, de nem döntesz;
   - **Approve**: rendben van, beolvasztható;
   - **Request changes**: ezt javítani kell, mielőtt bekerül.

5. **Submit review**: Anna most kapja meg az összes megjegyzést egyszerre.

A saját pull requestedet nem tudod jóváhagyni: ehhez másik ember kell.

Bence a `varga judit` szöveget írta be, és a program nem talált semmit, pedig a listában két Varga Judit-könyv van. Ezt a sort jelölte meg:

```text
foreach (Book book in books.Where(b => b.Author == author))
```

**Mit nézz, ha te vagy az átnéző?**

- Azt csinálja-e, amit az issue kér? Menj végig az „akkor kész, ha” listán.
- Mi történik üres, hibás vagy szokatlan bemenetre?
- Érted-e a kódot magyarázat nélkül? Ha nem, a kérdésed is hasznos megjegyzés.
- Beszédesek-e a nevek, maradt-e benne felesleges, kikommentezett kód?

**Hogyan írd meg?** A kódról írj, ne az emberről, és mondd meg, mi a baj, ne csak azt, hogy baj van:

| így ne | így igen |
|---|---|
| „Ez rossz.” | „`varga judit` beírására nincs találat, mert az `==` megkülönbözteti a kis- és nagybetűt.” |
| „Miért nem figyelsz a listára?” | „Az issue második pontja még hiányzik.” |
| „Írd át.” | „Mi lenne, ha a feltétel külön metódusba kerülne? Kétszer is szerepel.” |

<div class="trap">

**Tipikus hiba**: az átnéző megnyitás nélkül rányom az **Approve** gombra, mert „biztos jó”. Ha a hiba így kerül az alapágba, az már kettőtöké. Tíz perc átnézés kevesebb, mint egy délután hibakeresés.

</div>

## 10.6. Javítás az átnézés után

Annának **nem kell új pull requestet nyitnia**. Ugyanazon az ágon dolgozik tovább, és feltölti a javítást. A feltétel új alakja:

```text
b => b.Author.Equals(author, StringComparison.CurrentCultureIgnoreCase)
```

```text
PS …\BookShopCLI> git add .
PS …\BookShopCLI> git commit -m "A keresés nem különbözteti meg a kis- és nagybetűt"
[author-search cdcb06b] A keresés nem különbözteti meg a kis- és nagybetűt
 1 file changed, 1 insertion(+), 1 deletion(-)
PS …\BookShopCLI> git push
To https://github.com/<felhasználónév>/BookShopCLI.git
   0e89260..cdcb06b  author-search -> author-search
```

A pull request a push után **magától frissül**. Anna a megjegyzésre válaszol („javítva”), Bence újra kipróbálja, és ha jó, **Approve**.

Nem muszáj minden megjegyzéssel egyetértened. Ha szerinted a te megoldásod a jobb, írd meg, miért. Ha három váltás után sem jutottatok dűlőre, beszéljétek meg élőben, és az eredményt írjátok a pull requestbe.

## 10.7. Ha közben megváltozott az alapág

Amíg Anna dolgozott, Bence egy másik munkája bekerült az alapágba. Anna ilyenkor a **saját ágába** hozza át az újdonságot:

```text
PS …\BookShopCLI> git switch main
PS …\BookShopCLI> git pull
PS …\BookShopCLI> git switch author-search
PS …\BookShopCLI> git merge main --no-edit
Auto-merging Program.cs
Merge made by the 'ort' strategy.
 Program.cs | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
PS …\BookShopCLI> git push
To https://github.com/<felhasználónév>/BookShopCLI.git
   cdcb06b..3e69b0f  author-search -> author-search
```

Ha ugyanazt a sort írtátok át, a merge ütközéssel áll meg: a 8.7. (Visual Studio) vagy a 8.8. rész (terminál) szerint oldd fel, és a feloldás után jöhet a push. A pull request oldala ütközésnél nem engedi a beolvasztást, amíg ezt el nem végzed.

Egyszerű ütközést a böngészőben is feloldhatsz: **Resolve conflicts** → a jelölősorok kitakarítása → **Mark as resolved** → **Commit merge**. A programot viszont ott nem tudod kipróbálni, ezért a gépeden biztosabb.

## 10.8. Beolvasztás és takarítás

Bence jóváhagyta, ütközés nincs. A pull request alján:

1. Kattints a **Merge pull request**, majd a **Confirm merge** gombra.
2. Megjelenik az ág törlésére szolgáló gomb (**Delete branch**): kattints rá. A GitHubon lévő ágra már nincs szükség.

A gépeden még a régi állapot van. Hozd le az újat, és töröld a helyi ágat is:

```text
PS …\BookShopCLI> git switch main
PS …\BookShopCLI> git pull
Updating 18d1aed..2ecf094
Fast-forward
 Program.cs | 8 ++++++++
 1 file changed, 8 insertions(+)
PS …\BookShopCLI> git branch -d author-search
Deleted branch author-search (was 3e69b0f).
PS …\BookShopCLI> git fetch --prune
From https://github.com/<felhasználónév>/BookShopCLI
 - [deleted]         (none)     -> origin/author-search
```

A `git fetch --prune` a GitHubon már törölt ágak helyi nyomát takarítja el: nélküle a `git branch -a` továbbra is kiírná a `remotes/origin/author-search` sort.

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod a pull requestet. | Lila **Merged** felirat áll rajta. |
| Megnyitod az `#1` issue-t. | Lezárult (**Closed**), mert a leírásban ott volt a `Closes #1`. |
| Lefuttatod: `git log --oneline --graph -5` | A legfelső commit üzenete *Merge pull request #2 from …* kezdetű. |
| Elindítod a programot az alapágon. | Az új keresés működik. |

<div class="decision">

**Jó tudni**: a **Merge pull request** gomb melletti nyílnál más módok is vannak. A **Squash and merge** az ág összes commitját egyetlen committá gyúrja össze az alapágon. Ilyenkor a `git branch -d` ezt írja: *the branch … is not fully merged*, mert az eredeti commitok tényleg nincsenek az alapágban. Ha a pull request oldalán a **Merged** felirat áll, nyugodtan törölheted: `git branch -D <ág>`. Vizsgaremekhez az alapértelmezett mód a jobb: megmarad, ki mit írt.

</div>

## 10.9. Kell ez kétfős csapatban is?

Igen, de nem mindenhez. Egyezzetek meg előre:

| Mikor? | Mit csináltok? |
|---|---|
| új funkció, hibajavítás, adatbázis-módosítás | issue, ág, pull request, átnézés |
| elütés a README-ben | ág és pull request, átnézés nélkül is mehet |
| közvetlen commit az alapágba | soha |

**Le is tilthatjátok** a közvetlen feltöltést: a repó beállításai között az alapághoz ágvédelem (branch protection) adható, amely pull requestet és jóváhagyást követel. Az ingyenes GitHub-fióknál ez csak **publikus** repónál elérhető; privátnál a megállapodásotok pótolja.

A pull requestek később is dolgoznak helyettetek: a repóban látszik, ki melyik részt írta, ki nézte át, és miért döntöttetek így. Ha a csapatmunkáról kell beszélnetek, ez a bizonyíték.

## 10.10. Hibakereső

| Mit látsz? | Mi az oka? | Mit tegyél? |
|---|---|---|
| Nincs sárga sáv a repó főoldalán. | Nem töltötted fel az ágat, vagy már régebben volt. | `git push`; utána **Pull requests** fül → **New pull request**. |
| *There isn't anything to compare.* | A két ág egyforma: nem commitoltál, vagy felcserélted a **base** és a **compare** ágat. | `git status`, `git log --oneline -3`; nézd meg a két ág sorrendjét. |
| A pull requestben idegen változások is vannak. | Nem a friss alapágból nyitottál ágat, hanem egy másik munkaágból. | Következő alkalommal előbb `git switch main` és `git pull`. Most: várd meg, amíg a másik ág bekerül, a lista utána letisztul. |
| Nem tudod a csapattársadat felelősnek vagy átnézőnek választani. | Nem fogadta el a meghívót. | 8.2. rész, 3. lépés. |
| Az **Approve** nem választható. | A saját pull requestedet nézed. | Kérj meg mást. |
| A beolvasztás gombja nem használható, a lap ütközést jelez. | Az alapágon ugyanazt a sort módosították. | 10.7. rész. |
| Az issue nyitva maradt a beolvasztás után. | Hiányzott a `Closes #<szám>`, vagy a pull request nem az alapágba ment. | Zárd le kézzel: **Close issue**. |
| `error: the branch '…' is not fully merged.` | Squash and merge volt, vagy tényleg van beolvasztatlan commitod. | Ha a pull requesten **Merged** áll: `git branch -D <ág>`. Ha nem, előbb nézz utána. |

## 10.11. Ellenőrzőlista egy pull requesthez

**Mielőtt megnyitod**:

- a program lefordul, elindul, és kipróbáltad az „akkor kész, ha” lista minden pontját;
- a **Files changed** fülön csak a feladathoz tartozó változás van;
- a leírásban ott a `Closes #<szám>`.

**Mielőtt jóváhagyod**:

- lehoztad és elindítottad;
- hibás bemenettel is kipróbáltad;
- minden sorát érted.

**A beolvasztás után**:

- az ág törölve a GitHubon és a gépeden;
- a feladat a tábla „kész” oszlopában van;
- a többiek tudják, hogy érdemes pullt csinálniuk.
