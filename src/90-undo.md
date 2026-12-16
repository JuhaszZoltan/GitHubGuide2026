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
