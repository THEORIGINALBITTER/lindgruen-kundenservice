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
# Wird in der Ansicht „Ordnersystem“ nicht gezeigt
UNSICHTBAR = {".DS_Store", "__pycache__", ".git", "settings.local.json"}


def lesen(datei):
    """Liest eine Textdatei, auch wenn Windows sie im älteren Format gespeichert hat."""
    try:
        return datei.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        return datei.read_text(encoding="cp1252", errors="replace")


def zeile(datei, name):
    """Liest eine Kopfzeile wie 'Von:' oder 'Status:'; fehlt sie, None."""
    if not datei.exists():
        return None
    treffer = re.search(rf"^{name}:[ \t]*(.+)$", lesen(datei), re.M)
    return treffer.group(1).strip() if treffer else None


def pruefen(name, daten):
    """Vergleicht ein Ergebnis mit der Feldliste; wirft ValueError bei Fehlern."""
    if not isinstance(daten, dict) or set(daten) != FELDER:
        falsch = sorted(set(daten) ^ FELDER) if isinstance(daten, dict) else "kein JSON-Objekt"
        raise ValueError(f"{name}: Felder passen nicht zur Feldliste: {falsch}")
    if daten["kategorie"] not in KATEGORIEN:
        raise ValueError(f"{name}: unbekannte kategorie {daten['kategorie']!r}")
    if daten["dringlichkeit"] not in STUFEN:
        raise ValueError(f"{name}: unbekannte dringlichkeit {daten['dringlichkeit']!r}")
    for feld in ("kunde", "kontakt", "anliegen"):
        if not isinstance(daten[feld], str) or not daten[feld].strip():
            raise ValueError(f"{name}: {feld} ist Pflicht und muss Text sein")
    for feld in ("adresse", "gewuenschter_termin"):
        if daten[feld] is not None and not isinstance(daten[feld], str):
            raise ValueError(f"{name}: {feld} muss Text oder null sein")
    if not isinstance(daten["rueckruf_noetig"], bool):
        raise ValueError(f"{name}: rueckruf_noetig muss true oder false sein")
    fehlt = daten["fehlende_angaben"]
    if not isinstance(fehlt, list) or not all(isinstance(x, str) for x in fehlt):
        raise ValueError(f"{name}: fehlende_angaben muss eine Liste von Texten sein")


def empfaenger(fall):
    """Mailadresse aus der Zeile Von: der Quellmail, sonst None."""
    treffer = re.search(r"[^\s<>]+@[^\s<>]+", zeile(PROJEKT / "postfach" / f"{fall}.txt", "Von") or "")
    return treffer.group(0) if treffer else None


def bauen():
    faelle = []
    for datei in sorted((PROJEKT / "ausgaben").glob("*.json")):
        daten = json.loads(datei.read_text(encoding="utf-8"))
        pruefen(datei.name, daten)
        fall = datei.stem
        faelle.append({
            "fall": fall,
            "daten": daten,
            "empfaenger": empfaenger(fall),
            "entwurf": zeile(PROJEKT / "entwuerfe" / f"{fall}.txt", "Status"),
        })

    faelle.sort(key=lambda f: STUFEN.index(f["daten"]["dringlichkeit"]))
    vorlagen = {s: (PROJEKT / "vorlagen" / f"{s}.txt").read_text(encoding="utf-8") for s in STUFEN}

    dateien = {
        kasten: [{"pfad": d.relative_to(PROJEKT).as_posix(), "text": lesen(d)}
                 for muster in liste for d in sorted(PROJEKT.glob(muster))]
        for kasten, liste in VORSCHAU.items()
    }

    # Alle Dateien für die Ansicht „Ordnersystem“
    baum = sorted({"index.html"} | {
        d.relative_to(PROJEKT).as_posix() for d in PROJEKT.rglob("*")
        if d.is_file() and not UNSICHTBAR & set(d.relative_to(PROJEKT).parts)
    })

    inhalt = json.dumps({"faelle": faelle, "vorlagen": vorlagen, "dateien": dateien, "baum": baum}, ensure_ascii=False).replace("<", "\\u003c")
    seite = (PROJEKT / "dashboard" / "seite.html").read_text(encoding="utf-8")
    (PROJEKT / "index.html").write_text(seite.replace("__DATEN__", inhalt), encoding="utf-8")
    print(f"index.html gebaut: {len(faelle)} Fälle")


if __name__ == "__main__":
    try:
        bauen()
    except ValueError as fehler:
        sys.exit(str(fehler))
