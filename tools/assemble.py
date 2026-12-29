"""Az útmutató .md fájljának összeállítása a src mappa részeiből.
Használat: python3 tools/assemble.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = "github-guide.md"
PARTS = [
    "cover.md",
    "10-git.md",
    "20-github.md",
    "vscode-1-ide.md",
    "vscode-2-terminal.md",
    "vs-1-ide.md",
    "vs-2-terminal.md",
    "70-github-web.md",
    "80-branches.md",
    "90-undo.md",
    "100-team-on-github.md",
]

body = [(SRC / part).read_text(encoding="utf-8").strip() for part in PARTS]
(ROOT / OUT).write_text("\n\n".join(body) + "\n", encoding="utf-8", newline="\n")
print(f"kész: {OUT}")
