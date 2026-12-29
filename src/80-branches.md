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
