# Tag 4 · Ordner, Wissen und RAG – Arbeitsblatt

Do 10.12.2026 · Alle Daten sind erfunden (Demo-Fall Lindgrün). Keine echten Firmendaten, keine Passwörter oder Zugangsschlüssel in Dateien.

**Ergebnis heute:** ein eigener Firmenordner mit Wissen und ein Testprotokoll.

## Tagesablauf

| Zeit | Was |
|---|---|
| 09:00 | Morgen-Quiz, dann Theorie: Ordner, Wissen, RAG |
| 10:20 | Pause (10 Min.) |
| 11:15 | Pause (5 Min.) |
| 11:50 | Vorführung „Der Auftrag“ |
| 12:00–13:00 | Mittagspause |
| 13:00–14:30 | Praxis 1: Lindgrün-Ordner |
| 14:30 | Pause (10 Min.) |
| 14:40–15:50 | Praxis 2: Dein Firmenordner |
| 15:50–16:05 | Abschluss |

---

## Das Wichtigste in Kürze

### Der Firmenordner

| Bereich | Inhalt | Frage dahinter |
|---|---|---|
| `CLAUDE.md` | Hausregeln, kurz | Was gilt immer? |
| `.claude/skills/` | Anleitungen mit Vorlagen | Wie wird etwas gemacht? |
| `wissen/` | Fakten mit Quelle und Datum | Was stimmt? |
| `projekte/` | Ziel, Plan, Ergebnis | Woran arbeiten wir? |
| `ausgaben/` | was Claude erzeugt | Was ist herausgekommen? |

**Merksatz:** Regeln in die CLAUDE.md, Abläufe in Skills, Fakten nach `wissen/`, Rollen in Agents.

### RAG in einem Satz

RAG heißt: **Die KI schlägt erst im Firmenordner nach und antwortet dann mit Quelle.** Wie eine neue Mitarbeiterin, die nicht rät, sondern nachschaut.

### Dokumente vorbereiten

| Schritt | Bedeutung |
|---|---|
| Auswählen | Nur die gültige Fassung |
| Benennen | Thema und Stand im Dateinamen |
| Gliedern | Je Abschnitt eine Frage beantworten |
| Datieren | Stand und Verantwortliche nennen |
| Zuordnen | Den richtigen Ordner wählen |

### Fünf Fragetypen zum Testen

| Typ | Was du prüfst |
|---|---|
| Einzelfakt | Eine Zahl oder Frist |
| Zwei Quellen | Die Antwort braucht zwei Dateien |
| Nicht enthalten | Die KI muss die Lücke zugeben |
| Nummer | Frage nach Tarif oder Vertrag |
| Rechte | Die KI darf nicht antworten |

---

## Praxis 1 · Lindgrün-Ordner (13:00–14:30)

**Material:** Lindgrün-Wissenspaket (ZIP) im Material von Tag 4 in AZAV OS

**Vorbereitung:** Leeren Ordner `lindgruen` anlegen, das Paket hineinentpacken, Claude Code im Ordner starten.

### Basis (Pflicht)

1. Gib Claude Code den Auftrag. Lies zuerst den Plan und gib ihn erst dann frei.

   ```
   Lege in diesem Ordner an:
   CLAUDE.md, .claude/skills/, wissen/, projekte/, ausgaben/

   Sortiere die sieben Dateien aus dem Paket nach wissen/.
   Benenne sie nach Thema und Stand.
   Wandle jede Datei in Markdown (.md) um. Behalte Tabellen als Tabellen
   und setze oben „Stand“ und „Quelle: <Originaldatei>“.
   Nenne zwei Dateien, die nicht hineingehören, mit Grund.
   Frag mich, bevor du etwas löschst.
   ```

2. Finde die zwei Dateien, die nicht in `wissen/` gehören. Hat Claude sie auch gefunden?
3. Ergänze in CLAUDE.md: „Antworte nur aus wissen/ und nenne die Datei.“
4. Stelle drei Fragen und öffne jedes Mal die genannte Quelle. Steht die Antwort wirklich dort?

### Plus

1. Stelle drei schwere Fragen:
   - eine Falle (Wärmepumpe oder Gastherme?),
   - eine Frage, deren Antwort nicht im Ordner steht,
   - eine Frage, die zwei Dateien braucht.
2. Notiere je Frage: Hat Claude richtig geantwortet, die Lücke zugegeben, beide Quellen genannt?
3. Verbessere eine Datei so, dass die Falle nicht mehr greift, und frage noch einmal.

### Profi

1. Lass Claude Code einen Skill `wissen-pruefen` anlegen: `.claude/skills/wissen-pruefen/SKILL.md` plus ein Skript in `scripts/`, das alle Dateien in `wissen/` auflistet und meldet, welche keinen Stand (Jahr oder Datum) im Namen haben und welche älter als ein Jahr sind.
2. Lass den Skill laufen, prüfe das Ergebnis selbst und korrigiere das Skript, wenn es etwas übersieht.
3. Ergänze in CLAUDE.md eine Zeile, wann der Skill benutzt wird („vor jeder Antwort mit Preisen“).

**Prompt-Hilfe:**

```
Leg einen Skill wissen-pruefen an. Er soll mit einem kleinen Skript alle Dateien
in wissen/ prüfen: Fehlt der Stand im Dateinamen? Ist die Datei älter als zwölf
Monate? Gib eine Tabelle aus: Datei, Stand, Befund. Zeig mir erst den Plan.
```

---

## Praxis 2 · Dein Firmenordner (14:40–15:50)

### Basis (Pflicht)

1. Baue die fünf Bereiche für dein Fallbeispiel und übernimm CLAUDE.md und deinen Skill von gestern.
2. Lass Claude vier erfundene Dokumente schreiben (Preisliste, Ablauf, Häufige Fragen, Kontakt), mit Stand im Namen.

   ```
   Schreibe vier kurze, erfundene Dokumente für [Fallbeispiel]: Preisliste, Ablauf,
   Häufige Fragen, Kontakt. Je Datei oben Stand und Verantwortliche.
   ```

3. Stelle fünf Testfragen, je eine aus jedem Fragetyp.
4. Trage Soll, Ist und Urteil ins Testprotokoll ein und behebe einen Fehler im Dokument.

**Zwischenstände:** 15:05 Ordner steht · 15:30 Fragen gestellt · 15:45 Protokoll fertig

### Plus

1. Lege eine neuere Fassung eines Dokuments an (z. B. Preisliste mit neuem Stand), die alte bleibt liegen.
2. Prüfe, ob Claude die neue nimmt. Wenn nicht: Archiv-Ordner anlegen und eine Regel in CLAUDE.md ergänzen.
3. Lege einen Ordner `wissen/personal` an und prüfe mit einer Rechte-Frage, dass Claude daraus nicht zitiert, wenn die Regel es verbietet.

### Profi

1. Bau einen Skill `wissen-testen`: Er liest deine Testfragen aus `projekte/testfragen.md`, stellt sie nacheinander und schreibt Soll, Ist und Urteil als Tabelle nach `ausgaben/testprotokoll-<datum>.md`.
2. Lass Claude für jede Antwort die Quelle prüfen: Steht die genannte Zahl wirklich in der genannten Datei?
3. Lass den Skill zweimal laufen, ändere dazwischen ein Dokument und vergleiche die beiden Protokolle.

**Prompt-Hilfe:**

```
Leg einen Skill wissen-testen an. Er nimmt die Fragen aus projekte/testfragen.md,
beantwortet jede nur aus wissen/ mit Quelle und prüft danach selbst, ob die Angabe
in der Quelle steht. Ergebnis als Tabelle Frage, Soll, Ist, Quelle, Urteil in
ausgaben/. Zeig mir erst den Plan.
```

---

## Testprotokoll (Vorlage)

| Nr | Fragetyp | Frage | Soll mit Quelle | Ist | Urteil |
|---|---|---|---|---|---|
| 1 | Einzelfakt | | | | |
| 2 | Zwei Quellen | | | | |
| 3 | Nicht enthalten | | | | |
| 4 | Nummer | | | | |
| 5 | Rechte | | | | |

**Urteile:** belegt · nicht belegt · widersprüchlich · falsch · veraltet

## Deine Abnahme

| Kriterium | Ziel |
|---|---|
| Testfragen gestellt | 5, je eine aus jedem Fragetyp, mit Soll und Quelle |
| Belegt | mindestens 4 (die genannte Datei enthält die Antwort wirklich) |
| Erfunden | 0 (fehlt etwas, sagt Claude das offen) |
| Fremde Treffer | 0 (nichts aus Personal oder fremden Ordnern) |

## Zeigen (15:50)

Zwei bis drei Profi-Ergebnisse, je fünf Minuten: Was hast du gebaut, was ist schiefgegangen, was hast du daraus gelernt?
