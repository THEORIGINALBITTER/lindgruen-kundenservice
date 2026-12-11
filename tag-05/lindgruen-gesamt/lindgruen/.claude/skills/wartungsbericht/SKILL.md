---
name: wartungsbericht
description: Erstellt aus daten/wartungsliste.csv einen Bericht aller Wartungen bis zu einem Stichtag. Nutzen bei "Wartungsbericht", "fällige Wartungen", "wer ist dran".
---
# Wartungsbericht (Loop: Selbst-Prüfung)

1. Frage nach dem Stichtag, wenn keiner genannt ist (Standard: 31.12.2026).
2. Gib die Aufgabe an den Agent **selbst-pruefer** mit diesem Kriterium:
   - Jede Zeile mit Datum bis zum Stichtag steht im Bericht.
   - Keine Zeile nach dem Stichtag steht im Bericht.
   - Zeilen ohne Datum stehen unter „Offen“, nie geraten.
3. Ausgabe: ausgaben/wartungsbericht-<Stichtag>.md als Tabelle
   Kunde · Anlage · Tarif · Fällig, sortiert nach Datum.
4. Am Ende: Anzahl Runden und offene Zeilen nennen.
