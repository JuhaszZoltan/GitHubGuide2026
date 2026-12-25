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
