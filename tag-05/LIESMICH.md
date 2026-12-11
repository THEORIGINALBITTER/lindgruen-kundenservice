# Lindgrün komplett – so ist ein Firmenordner mit Skills, Agents und Loops aufgebaut

Alle Daten sind erfunden. Ordner entpacken, darin `claude` starten.
Versteckter Ordner `.claude`: am Mac mit Cmd + Shift + . einblenden.

## Aufbau
```
lindgruen-komplett/
├── CLAUDE.md                         Regeln, Loop-Grenze, Freigaben (gilt immer)
├── eingang/ (5 Mails) · erledigt/    Kundenmails
├── entwuerfe/                        Antworten von Claude
├── ausgang/                          nur freigegebene Antworten
├── wissen/ (5 Dateien)               Fakten mit Stand im Namen
├── archiv/                           alte Preisliste 2025
├── nicht-in-wissen/                  Urlaubsplanung (vertraulich)
├── projekte/testfragen.md            Testfragen mit Soll
├── ausgaben/                         Berichte und Testprotokolle
└── .claude/
    ├── settings.json                 was Claude darf, was nicht
    ├── skills/                       WIE
    │   ├── mail-antworten/           Loop: Macher und Prüfer
    │   ├── mail-versenden/           Loop: Human in the Loop
    │   ├── kundenfrage-beantworten/  Antwort mit Quelle + quellen-pruefer
    │   ├── wissen-pruefen/           Skript: Stand und Alter prüfen
    │   └── wissen-testen/            Loop: Test-Loop
    └── agents/                       WER
        ├── macher.md                 schreibt Entwürfe
        ├── pruefer.md                prüft Entwürfe, nur lesen
        ├── quellen-pruefer.md        prüft Quellen, nur lesen
        └── wissens-ordner.md         sortiert neue Dokumente
```

## Wo welcher Loop steckt
| Loop | Datei | Erkennungszeile |
|---|---|---|
| Selbst-Prüfung | kundenfrage-beantworten/SKILL.md | „Ist das Urteil nicht belegt: korrigieren“ |
| Macher und Prüfer | mail-antworten/SKILL.md | „FEHLER? macher behebt … Zurück zu 3.“ |
| Test-Loop | wissen-testen/SKILL.md | „Vergleiche mit Soll mit Quelle“ |
| Human in the Loop | mail-versenden/SKILL.md, CLAUDE.md | „Frage, welche freigegeben sind“ |
| Zeit-Loop (Modul 2) | mail-antworten/SKILL.md | „nur Mails ohne Entwurf“, erledigt/ |

Die Grenze für alle Loops steht in CLAUDE.md: höchstens 3 Runden.

## Ausprobieren
1. `/agents` – zeigt die vier Agents
2. „Arbeite das Postfach ab.“ – mail-antworten mit Macher und Prüfer
3. `/mail-versenden` – du entscheidest, was in ausgang/ kommt
4. „Was kostet die Wartung einer Gastherme?“ – Antwort mit Quelle
5. `/wissen-testen` – Testprotokoll in ausgaben/
6. `/wissen-pruefen` – Tabelle mit Stand und Befund

## Aufgaben zum Verstehen
- Öffne jede Datei in .claude/ und markiere: Frontmatter, Kriterium, Stopp, Freigabe.
- Warum hat pruefer kein Write in tools?
- Was passiert nach 3 Runden ohne OK?
