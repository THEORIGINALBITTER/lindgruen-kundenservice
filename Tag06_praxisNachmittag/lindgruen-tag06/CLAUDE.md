# Lindgrün Servicepostfach – Tag 6: Strukturierte Ausgaben

Übungsprojekt: Kundenmails aus dem Servicepostfach der Lindgrün Haustechnik (Heizung und Sanitär) werden ausgelesen und als JSON gespeichert. Alle Daten sind erfunden. Programmcode gibt es nur für das Dashboard (`dashboard/`), keine Tests.

## Ordner

| Pfad | Inhalt |
|---|---|
| `postfach/` | Quellmails als Textdateien (`mail-1.txt` bis `mail-3.txt`) |
| `feldliste.md` | Verbindliche Felder, erlaubte Werte und Regeln |
| `ausgaben/` | Ziel für die JSON-Ergebnisse |
| `entwuerfe/` | Notfall-Antworten mit Status (Entwurf oder gesendet) |
| `vorlagen/` | Antwortvorlagen je Dringlichkeit (`hoch.txt`, `normal.txt`, `niedrig.txt`) |
| `dashboard/` | `bauen.py` (Bau-Skript), `seite.html` (Aufbau der Seite) und `start.py` (Server, für Mac und Windows) |
| `index.html` | Fertiges Dashboard, wird erzeugt – nicht von Hand ändern |
| `start-mac.command`, `start-windows.bat` | Doppelklick: baut neu, startet den lokalen Server und öffnet den Browser |
| `.claude/skills/notfall-mail/` | Skill: Ablauf vom Notfall bis zum Versand |
| `.claude/agents/notfall-mail.md` | Agent: schreibt den Text der Notfall-Antwort |
| `CLAUDE-ergaenzung-tag06.md` | Vorlage für die Regeln unten, hier bereits übernommen |

## Feldliste

@feldliste.md

## Strukturierte Ausgaben

- Was nicht im Text steht, ist `null`. Nichts erfinden – keine Telefonnummern, Adressen, Daten oder Beträge.
- Beim Auslesen nur die Felder aus `feldliste.md` verwenden, nur erlaubte Werte, genau so geschrieben.
- JSON-Ergebnisse als Datei in `ausgaben/` speichern, Dateiname wie die Quelle (`mail-1.txt` → `mail-1.json`).
- Vor dem Speichern den Plan zeigen.

## Notfälle

- Hat ein Ergebnis `dringlichkeit` = `hoch`, direkt nach dem Speichern des JSON den Skill `notfall-mail` ausführen, ohne auf eine Aufforderung zu warten.
- Tropfendes Wasser ist immer ein Notfall: `dringlichkeit` = `hoch`, auch wenn es nur wenig tropft (Beispiel: `mail-3.txt`).
- Der Entwurf entsteht sofort. Gesendet wird jede Mail erst nach einem ausdrücklichen Ja im Chat.

## Dashboard

- Nach jedem neuen oder geänderten JSON in `ausgaben/` ohne Aufforderung `python3 dashboard/bauen.py` im Projektordner ausführen. Bei Notfällen erst, wenn der Entwurf gespeichert ist.
- Ebenso nach Änderungen in `postfach/`, `vorlagen/`, `entwuerfe/`, an `feldliste.md`, `CLAUDE.md`, am Skill oder Agenten `notfall-mail` oder in `dashboard/`. Das Schaubild zeigt die Inhalte dieser Dateien.
- Meldet das Skript einen Fehler, das JSON anhand von `feldliste.md` und der Quellmail korrigieren, nicht die Prüfung umgehen.
- Neue Mails in `postfach/` zeigt das Dashboard von selbst an, wenn es über die Startdatei läuft. „Auslesen“ ruft Claude Code auf, zeigt die Felder zur Prüfung und speichert erst nach Klick auf „Speichern“. Bei `hoch` entsteht danach der Entwurf. Das Dashboard sendet nichts.
- `null` bleibt im JSON stehen. Im Dashboard heißt es „keine Angabe“, in den Antworten entfällt die Zeile.
