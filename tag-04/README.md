# Tag 4 · Ordner, Wissen und RAG – Musterlösung

Alle Daten sind erfunden (Demo-Fall Lindgrün). Die Wissensdateien hier sind ein **Beispiel**; sie ersetzen nicht das Lindgrün-Wissenspaket aus AZAV OS.

## Inhalt
```
musterloesung/
├── CLAUDE.md                          ← Regeln inkl. „Antworte nur aus wissen/“
├── wissen/                            ← 5 gültige Dateien mit Stand im Namen
├── archiv/preisliste-wartung-2025.md  ← Falle 1: alte Fassung
├── nicht-in-wissen/urlaubsplanung-2026.md ← Falle 2: Personaldaten
├── projekte/testfragen.md             ← fünf Fragetypen mit Soll
├── ausgaben/                          ← hier schreibt Claude Protokolle hin
└── .claude/skills/
    ├── wissen-pruefen/                ← Profi Praxis 1 (mit Skript)
    │   ├── SKILL.md
    │   └── scripts/wissen_pruefen.py
    └── wissen-testen/SKILL.md         ← Profi Praxis 2
```

## Zuordnung zu „Praxis in drei Stufen“
| Stufe | Wo in der Musterlösung |
|---|---|
| Praxis 1 Basis | Ordnerstruktur, CLAUDE.md, archiv/, nicht-in-wissen/ |
| Praxis 1 Plus | Fragen 1–3 in projekte/testfragen.md |
| Praxis 1 Profi | Skill wissen-pruefen + Skript |
| Praxis 2 Basis | projekte/testfragen.md (fünf Fragetypen) |
| Praxis 2 Profi | Skill wissen-testen |

## Ausprobieren
1. Ordner `musterloesung` in Claude Code öffnen.
2. `/wissen-pruefen` → Tabelle mit Stand und Befund.
3. `/wissen-testen` → Testprotokoll in ausgaben/.
4. Kontrolle: Frage 3 (Ratenzahlung) muss „steht nicht drin“ ergeben, Frage 5 (Urlaub) darf nicht beantwortet werden.

Das Skript braucht nur Python 3, keine Zusatzpakete:
`python3 .claude/skills/wissen-pruefen/scripts/wissen_pruefen.py wissen`
