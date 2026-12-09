"""Prüft Dateien in einem Wissensordner: Stand im Namen? Älter als 12 Monate?

Aufruf: python3 wissen_pruefen.py [ordner]   (Standard: wissen)
Stand wird zuerst aus dem Dateinamen gelesen (Jahr wie 2026 oder Datum wie 2026-12),
sonst aus "Stand TT.MM.JJJJ" im Text (auch in Word-Dateien).
"""
import re
import zipfile
import sys
from datetime import date
from pathlib import Path

ordner = Path(sys.argv[1] if len(sys.argv) > 1 else "wissen")
heute = date.today()

def stand_aus_name(name):
    m = re.search(r"(20\d{2})(?:-(\d{2}))?(?:-(\d{2}))?", name)
    if not m:
        return None
    return date(int(m.group(1)), int(m.group(2) or 1), int(m.group(3) or 1))

def stand_aus_text(pfad):
    try:
        if pfad.suffix.lower() == ".docx":
            with zipfile.ZipFile(pfad) as z:
                text = re.sub(r"<[^>]+>", " ", z.read("word/document.xml").decode("utf-8", "ignore"))
        else:
            text = pfad.read_text(encoding="utf-8", errors="ignore")
    except (OSError, KeyError, zipfile.BadZipFile):
        return None
    m = re.search(r"Stand:?\s*(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})", text)
    return date(int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else None

if not ordner.is_dir():
    sys.exit(f"Ordner nicht gefunden: {ordner}")

print("| Datei | Stand | Befund |")
print("|---|---|---|")
for pfad in sorted(p for p in ordner.rglob("*") if p.is_file()):
    befunde = []
    stand = stand_aus_name(pfad.name)
    if stand is None:
        befunde.append("kein Stand im Namen")
        stand = stand_aus_text(pfad)
    if stand is None:
        befunde.append("kein Stand gefunden")
    elif (heute - stand).days > 365:
        befunde.append("älter als 12 Monate")
    stand_text = stand.strftime("%d.%m.%Y") if stand else "–"
    befund = "⚠️ " + ", ".join(befunde) if befunde else "✅ ok"
    print(f"| {pfad.relative_to(ordner)} | {stand_text} | {befund} |")
