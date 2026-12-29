# Git és GitHub lépésről lépésre

[BMSZC Verebélÿ László Technikum](https://www.verebelyszki.hu/) | [NMSZC Szent-Györgyi Albert Technikum](https://szentgyorgyi-nmszc.hu/)

Képernyőképes útmutató kezdőknek: a GitHub-fióktól a beadott repóig, a csoportmunkáig és a hibák visszacsinálásáig. Visual Studio Code-hoz és Visual Studio 2026-hoz, a felületről és parancsokkal is.

**Legfrissebb verzió:** https://github.com/JuhaszZoltan/GitHubGuide2026/releases/latest

## Tartalom

| | fejezet | fájl | állapot |
|---|---|---|---|
| 1. | Verziókezelés és Git | `src/10-git.md` | másodvéleményre vár |
| 2. | GitHub, fiók létrehozása | `src/20-github.md` | másodvéleményre vár |
| 3. | Visual Studio Code: a felületről | `src/vscode-1-ide.md` | másodvéleményre vár |
| 4. | Visual Studio Code: parancsokkal | `src/vscode-2-terminal.md` | másodvéleményre vár |
| 5. | Visual Studio: a felületről | `src/vs-1-ide.md` | másodvéleményre vár |
| 6. | Visual Studio: parancsokkal | `src/vs-2-terminal.md` | másodvéleményre vár |
| 7. | A repó a GitHub weboldalán | `src/70-github-web.md` | másodvéleményre vár |
| 8. | Csoportmunka: ágak, összefésülés, szinkron | `src/80-branches.md` | másodvéleményre vár |
| 9. | Ha valami elromlott: visszaállás egy korábbi állapotra | `src/90-undo.md` | másodvéleményre vár |
| 10. | Csapatmunka a GitHubon: issue, pull request, kódátnézés | `src/100-team-on-github.md` | másodvéleményre vár |

Az egybefűzött szöveg a `github-guide.md`, a kész PDF a kiadások (Releases) között található.

## A PDF elkészítése

```text
sh tools/build.sh
```

A szkript a `src` mappa fejezeteiből összeállítja a `github-guide.md` fájlt, majd elkészíti a `github-guide.pdf` fájlt. Szükséges hozzá: Python 3, pandoc, Node.js és Playwright (Chromium).

## Környezet

A képernyőképek és a kimenetek Windowson készültek: Visual Studio 2026 (18.13), Visual Studio Code, Git for Windows 2.47. Más változatban egy-egy felirat vagy ablak eltérhet.

## Amit még nem próbáltunk ki

A lépések és a képernyőképek valódi gépen, végigkattintva készültek. Öt dolog kivétel: ezek leírása dokumentáció és a menüfeliratok alapján áll, élesben még nem ellenőriztük őket.

- **8.6. rész:** a Visual Studio *Merge branches* ablaka olyankor, amikor nincs várható ütközés (csak az ütközést jelző változatot láttuk).
- **8.6. rész:** az ág törlése a Git Repository ablakban (*Delete*): a menüpontot láttuk, a törlést nem futtattuk le.
- **8.5. rész:** a csapattárs feltöltött ágának kiválasztása az ágválasztó *Remotes* fülén.
- **8.6. rész:** a pull request gombfeliratai a GitHub weboldalán (*Compare & pull request*, *Create pull request*, *Merge pull request*, *Confirm merge*).
- **10. fejezet:** a GitHub weboldalán végzett lépések és gombfeliratok (issue, feladattábla, pull request, kódátnézés). A fejezet Git-parancsait lefuttattuk, a weboldal lépéseit két fiókkal még nem kattintottuk végig, ezért képernyőkép sincs hozzájuk.

Ha valamelyik nálad másképp működik, jelezd egy issue-ban.

## Licenc

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu)

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/)
