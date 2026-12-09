# Lindgrün Haustechnik – Kursbeispiel für Claude Code

Zeigt das Zusammenspiel von CLAUDE.md, Skills und Agents. Alle Daten sind erfunden.

## Struktur
```
CLAUDE.md                          ← Regeln, gelten immer
eingang/                           ← 5 Kundenmails
entwuerfe/                         ← Antwortentwürfe (schreibt Claude)
intern/                            ← Notizen für Vertrieb + Buchhaltung
projekte/                          ← 2 Projekt-Updates
berichte/                          ← Berichte (schreibt Claude)
.claude/
├── skills/                        ← WIE etwas gemacht wird
│   ├── mail-antwort/SKILL.md      ← Mails einordnen + beantworten
│   ├── wochenuebersicht/SKILL.md  ← Mails zählen, Zeit schätzen
│   └── statusbericht/SKILL.md     ← Statusbericht aus Updates
└── agents/                        ← WER es macht oder prüft
    ├── pruefer.md                 ← prüft Entwürfe, nur lesen
    ├── angebot.md                 ← Vertrieb: bereitet Angebote vor
    ├── buchhaltung.md             ← prüft Rechnungsrückfragen
    └── projektleitung.md          ← bewertet Projekte, nur lesen
```

## Zusammenspiel
| Skill | nutzt Agent | Ergebnis |
|---|---|---|
| mail-antwort | angebot, buchhaltung, pruefer | Entwürfe in entwuerfe/, Notizen in intern/ |
| statusbericht | projektleitung | Bericht in berichte/ |
| wochenuebersicht | – | Auswertung in berichte/ |

## Starten
1. Repository klonen oder als ZIP herunterladen und entpacken.
2. Im Ordner `claude` starten.
3. Ausprobieren:
   - „Arbeite das Postfach ab.“ oder `/mail-antwort`
   - „Erstelle den Statusbericht.“ oder `/statusbericht`
   - „Wie viele Mails waren es diese Woche?“ oder `/wochenuebersicht`
   - `/agents` zeigt beide Agents
