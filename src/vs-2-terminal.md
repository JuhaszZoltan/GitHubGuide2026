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
