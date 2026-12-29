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
