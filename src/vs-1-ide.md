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
