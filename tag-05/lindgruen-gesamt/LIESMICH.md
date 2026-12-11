# Lindgrün Haustechnik – der komplette Firmenordner

Alles aus Woche 1 in einem Ordner: CLAUDE.md, Wissen (RAG), Skills, Agents,
fünf Arten von Loops und Human in the Loop. Alle Daten sind erfunden.

Ordner entpacken, darin `claude` starten. `.claude` ist versteckt
(Mac: Cmd + Shift + . · Windows: meist sichtbar).

## Aufbau
```
lindgruen/
├── CLAUDE.md                         Regeln, Loop-Grenze 3 Runden, Freigaben
├── eingang/  (5 Mails) · erledigt/   Kundenmails
├── entwuerfe/                        Antworten von Claude
├── ausgang/                          nur freigegebene Antworten
├── intern/                           Notizen für Vertrieb und Buchhaltung
├── wissen/   (5 Dateien)             Fakten mit Stand im Namen (RAG)
├── archiv/                           alte Preisliste 2025
├── nicht-in-wissen/                  Urlaubsplanung (vertraulich)
├── daten/wartungsliste.csv           12 Wartungen, eine ohne Datum
├── projekte/                         testfragen.md, 2 Projekt-Updates
├── ausgaben/                         Wartungsbericht, Testprotokolle
├── berichte/                         Statusberichte
└── .claude/
    ├── settings.json                 was Claude darf und was nicht
    ├── skills/                       WIE
    │   ├── mail-antworten/           Macher + Prüfer, max. 3 Runden
    │   ├── mail-versenden/           Human in the Loop
    │   ├── kundenfrage-beantworten/  Antwort mit Quelle
    │   ├── wartungsbericht/          Selbst-Prüfung
    │   ├── wissen-testen/            Test-Loop
    │   ├── wissen-pruefen/           Skript: Stand und Alter
    │   └── statusbericht/            Projekte mit Ampel
    └── agents/                       WER
        ├── macher.md                 schreibt Entwürfe
        ├── pruefer.md                prüft Entwürfe (nur lesen)
        ├── selbst-pruefer.md         macht und prüft allein
        ├── test-pruefer.md           Testfragen gegen Soll
        ├── quellen-pruefer.md        prüft Quellen (nur lesen)
        ├── freigabe-assistent.md     bereitet Freigabe vor
        ├── wissens-ordner.md         sortiert neue Dokumente
        ├── angebot.md                Vertrieb (nur lesen)
        ├── buchhaltung.md            Rechnungen (nur lesen)
        └── projektleitung.md         Ampel für Projekte (nur lesen)
```

## Die fünf Loops und wo sie stecken
| Loop | Skill | Agent(s) |
|---|---|---|
| Selbst-Prüfung | wartungsbericht | selbst-pruefer |
| Macher und Prüfer | mail-antworten | macher, pruefer |
| Test-Loop | wissen-testen | test-pruefer, quellen-pruefer |
| Human in the Loop | mail-versenden | freigabe-assistent |
| Zeit-Loop (Modul 2) | mail-antworten | „nur Mails ohne Entwurf“, erledigt/ |

Grenze für alle Loops (CLAUDE.md): höchstens 3 Runden, je Runde ein Fehler.

## Wer greift wo (Beispiel Frau Sommerfeld)
Mail in eingang/ → CLAUDE.md (Regeln) → Skill mail-antworten →
macher (Fakten aus wissen/) → pruefer → Fehler? zurück, max. 3 →
Mensch mit /mail-versenden → ausgang/

## Ausprobieren
1. `/agents` – alle Agents ansehen
2. `/wartungsbericht` – Bericht bis 31.12.2026, Herr Lange steht unter „Offen“
3. „Arbeite das Postfach ab.“ – Macher und Prüfer, Ergebnis in entwuerfe/
4. `/mail-versenden` – du entscheidest, was in ausgang/ kommt
5. „Was kostet die Wartung einer Gastherme?“ – 149 € mit Quelle
6. `/wissen-testen` – Testprotokoll in ausgaben/
7. `/wissen-pruefen` – Stand und Alter aller Wissensdateien
8. `/statusbericht` – Ampel für Kita Sonnenhof und Wohnanlage Mühlbach

## Aufgaben zum Verstehen
- Markiere in jeder Agent-Datei: Kriterium, Verbesserung, Stopp.
- Welche Agents dürfen nicht schreiben, und warum?
- Lege die Preisliste 2025 zurück nach wissen/ und starte /wissen-testen. Was ändert sich?
