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
