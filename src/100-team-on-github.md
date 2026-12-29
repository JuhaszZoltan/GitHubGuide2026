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
