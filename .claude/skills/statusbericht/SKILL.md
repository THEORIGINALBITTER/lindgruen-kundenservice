---
name: statusbericht
description: Erstellt einen wöchentlichen Statusbericht aus den Projekt-Updates in projekte/. Nutzen bei "Statusbericht", "Projektstatus", "Wochenstatus" oder "Updates zusammenfassen".
---
# Statusbericht erstellen

1. Lass den Agent **projektleitung** alle Updates in `projekte/` bewerten.
2. Schreibe aus seinem Ergebnis den Bericht nach dieser Vorlage.
3. Speichere ihn als `berichte/statusbericht-<Datum>.md`.

## Vorlage

# Statusbericht – <Datum>

| Projekt | Ampel | Stand | Entscheidung nötig |
|---|---|---|---|

## Kritisch
- je Projekt mit 🔴: Problem, Folge, vorgeschlagene Entscheidung

## Im Plan
- je Projekt mit 🟢 eine Zeile

Regel: maximal eine Seite, keine Vermutungen über das hinaus, was in den Updates steht.
