#!/usr/bin/env python3
"""Prüft alle SKILL.md, schreibt prompt.txt (ohne Kopfzeile) und baut optional ZIP-Dateien.

Aufruf:
  python3 scripts/pakete.py            # prüfen und prompt.txt schreiben
  python3 scripts/pakete.py --zip DIR  # zusätzlich je Skill eine ZIP-Datei nach DIR
"""
import re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

def kopfzeile(text, pfad):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"{pfad}: Kopfzeile fehlt")
    felder = dict(re.findall(r"^(\w+):\s*(.+)$", m.group(1), re.M))
    return felder, m.group(2).lstrip("\n")

fehler = []
skills = sorted(ROOT.glob("kapitel-*/*/SKILL.md"))
namen = set()
for p in skills:
    felder, rest = kopfzeile(p.read_text(encoding="utf-8"), p)
    name, beschr = felder.get("name", ""), felder.get("description", "")
    ordner = p.parent.name
    if not NAME_RE.match(name) or len(name) > 64:
        fehler.append(f"{p}: name '{name}' unzulässig")
    if name != ordner:
        fehler.append(f"{p}: name '{name}' ungleich Ordner '{ordner}'")
    if not beschr or len(beschr) > 1024:
        fehler.append(f"{p}: description fehlt oder länger als 1024 Zeichen")
    if name in namen:
        fehler.append(f"{p}: name '{name}' doppelt")
    namen.add(name)
    (p.parent / "prompt.txt").write_text(rest, encoding="utf-8")

if fehler:
    print("\n".join(fehler)); sys.exit(1)

if "--zip" in sys.argv:
    ziel = Path(sys.argv[sys.argv.index("--zip") + 1]); ziel.mkdir(parents=True, exist_ok=True)
    for p in skills:
        ordner = p.parent
        with zipfile.ZipFile(ziel / f"{ordner.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(ordner.rglob("*")):
                if f.is_file() and f.name != "prompt.txt":
                    z.write(f, f"{ordner.name}/{f.relative_to(ordner)}")
print(f"{len(skills)} Skills geprüft, prompt.txt aktualisiert.")
