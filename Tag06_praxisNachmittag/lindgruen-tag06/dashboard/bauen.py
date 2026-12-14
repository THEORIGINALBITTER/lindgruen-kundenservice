"""Baut index.html aus ausgaben/*.json und vorlagen/*.txt.

Aufruf im Projektordner: python3 dashboard/bauen.py
"""
import json
import re
import sys
from pathlib import Path

PROJEKT = Path(__file__).resolve().parent.parent
KATEGORIEN = {"Termin", "Reklamation", "Angebot", "Rechnung", "Sonstiges"}
STUFEN = ["hoch", "normal", "niedrig"]
FELDER = {"kategorie", "dringlichkeit", "kunde", "kontakt", "adresse", "anliegen",
          "gewuenschter_termin", "rueckruf_noetig", "fehlende_angaben"}


def zeile(datei, name):
    """Liest eine Kopfzeile wie 'Von:' oder 'Status:'; fehlt sie, None."""
    if not datei.exists():
        return None
    treffer = re.search(rf"^{name}:[ \t]*(.+)$", datei.read_text(encoding="utf-8"), re.M)
    return treffer.group(1).strip() if treffer else None


def pruefen(name, daten):
    if set(daten) != FELDER:
        sys.exit(f"{name}: Felder passen nicht zur Feldliste: {sorted(set(daten) ^ FELDER)}")
    if daten["kategorie"] not in KATEGORIEN:
        sys.exit(f"{name}: unbekannte kategorie {daten['kategorie']!r}")
    if daten["dringlichkeit"] not in STUFEN:
        sys.exit(f"{name}: unbekannte dringlichkeit {daten['dringlichkeit']!r}")
    if not isinstance(daten["fehlende_angaben"], list):
        sys.exit(f"{name}: fehlende_angaben muss eine Liste sein")


faelle = []
for datei in sorted((PROJEKT / "ausgaben").glob("*.json")):
    daten = json.loads(datei.read_text(encoding="utf-8"))
    pruefen(datei.name, daten)
    fall = datei.stem
    von = zeile(PROJEKT / "postfach" / f"{fall}.txt", "Von")
    adresse = re.search(r"[^\s<>]+@[^\s<>]+", von or "")
    faelle.append({
        "fall": fall,
        "daten": daten,
        "empfaenger": adresse.group(0) if adresse else None,
        "entwurf": zeile(PROJEKT / "entwuerfe" / f"{fall}.txt", "Status"),
    })

faelle.sort(key=lambda f: STUFEN.index(f["daten"]["dringlichkeit"]))
vorlagen = {s: (PROJEKT / "vorlagen" / f"{s}.txt").read_text(encoding="utf-8") for s in STUFEN}

# Inhalte für die Vorschau im Schaubild: Kasten -> Suchmuster
VORSCHAU = {
    "mail": ["postfach/*.txt"],
    "feldliste": ["feldliste.md"],
    "auslesen": ["CLAUDE.md"],
    "json": ["ausgaben/*.json"],
    "vorlagen": ["vorlagen/*.txt"],
    "bauen": ["dashboard/bauen.py"],
    "skill": [".claude/skills/notfall-mail/SKILL.md", ".claude/agents/notfall-mail.md"],
    "entwurf": ["entwuerfe/*.txt"],
}
dateien = {
    kasten: [{"pfad": d.relative_to(PROJEKT).as_posix(), "text": d.read_text(encoding="utf-8")}
             for muster in liste for d in sorted(PROJEKT.glob(muster))]
    for kasten, liste in VORSCHAU.items()
}

# Alle Dateien für die Ansicht „Ordnersystem“
UNSICHTBAR = {".DS_Store", "__pycache__", ".git", "settings.local.json"}
baum = sorted({"index.html"} | {
    d.relative_to(PROJEKT).as_posix() for d in PROJEKT.rglob("*")
    if d.is_file() and not UNSICHTBAR & set(d.relative_to(PROJEKT).parts)
})

inhalt = json.dumps({"faelle": faelle, "vorlagen": vorlagen, "dateien": dateien, "baum": baum}, ensure_ascii=False).replace("<", "\\u003c")
seite = (PROJEKT / "dashboard" / "seite.html").read_text(encoding="utf-8")
(PROJEKT / "index.html").write_text(seite.replace("__DATEN__", inhalt), encoding="utf-8")
print(f"index.html gebaut: {len(faelle)} Fälle")
