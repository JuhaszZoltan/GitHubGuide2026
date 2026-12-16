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
