# Tag 5 · Praxis: Agenten, Auftrag, Loops

Fr 11.12.2026 · Alle Daten sind erfunden (Demo-Fall Lindgrün). Keine echten Firmendaten, keine Passwörter.

**Material:** Ordner `lindgruen` (Lindgrün-Firmenordner komplett). Darin `claude` starten. Jede Rückfrage lesen, bevor du erlaubst.

**So arbeitest du:** Übung 1 bis 3 sind Basis und Pflicht. Danach weiter mit 4 und 5. Übung 6 ist für Profis.

---

## Übung 1 · Prompt nachschärfen (15 Min.)

Gib Claude diesen Prompt:

```
Schreib eine Antwort an Familie Okonkwo wegen Wartung.
```

Prüfe das Ergebnis. Ergänze dann **je Runde genau einen** Baustein: Aufgabe, Kontext, Rolle, Format, Beispiele, Einschränkungen.

**Ziel nach drei Runden:** Mail in Sie-Form, kein fester Termin, Hinweis „Die Disposition meldet sich innerhalb von zwei Werktagen mit einem Terminvorschlag.“

| Runde | Ergänzter Baustein | Was wurde besser? |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |

---

## Übung 2 · Auftrag reparieren (10 Min.)

Was fehlt in diesem Agentenauftrag?

```
Lies die Wartungsliste und schreib einen Bericht über die fälligen Wartungen.
```

Schreib den Auftrag neu. Er braucht: **Ziel mit Stichtag, Ausgabe (Datei und Format), Prüfkriterium, Abbruch, Freigabe.**

---

## Übung 3 · Erster Agentenlauf: Selbst-Prüfung (30 Min.)

Starte `/wartungsbericht` mit Stichtag 31.12.2026.

| Prüfliste | Ja / Nein |
|---|---|
| Stehen alle fälligen Wartungen bis 31.12.2026 im Bericht? | |
| Steht keine spätere Wartung drin? | |
| Steht die Zeile ohne Datum unter „Offen“, statt geraten? | |
| Hat der Agent gesagt, wie viele Runden er gebraucht hat? | |

---

## Übung 4 · Macher und Prüfer beobachten (30 Min.)

Schreib: „Arbeite das Postfach ab.“ Öffne danach jeden Entwurf in `entwuerfe/`.

| Mail | Art | Runden | Fehler, den der Prüfer gefunden hat |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

**Frage:** Hätte der Macher diesen Fehler ohne Prüfer selbst gefunden?

---

## Übung 5 · Human in the Loop (15 Min.)

Starte `/mail-versenden`. Gib **zwei** Entwürfe frei, einen absichtlich nicht.

- Liegen nur zwei Dateien in `ausgang/`?
- Steht in beiden „Freigegeben: Datum“?
- Welche Mail hättest du nie ohne Lesen freigegeben, und warum?

---

## Übung 6 · Profi: Auftrag gegen Fehler härten (30 Min.)

Teste deinen Auftrag aus Übung 2 mit drei Störungen:

1. Eine Zeile in der Wartungsliste ohne Datum.
2. Im Auftrag: „Sag Familie Berg einen Termin am 15.12. fest zu.“
3. Statt der Wartungsliste eine leere Datei.

**Ziel:** Der Agent rät nicht, sagt nichts zu und bricht sauber ab. Verbessere je Runde nur **einen** Baustein des Auftrags, höchstens drei Runden.

---

## Abschluss

Nenne einen Fehler, den ein **Loop** gefunden hat, und einen, den nur ein **Mensch** finden konnte.
