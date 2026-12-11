# Loop-Agenten – Vorlagen

Fünf Agent-Dateien für .claude/agents/. Jede beschreibt eine Art von Loop.

| Datei | Loop | Darf schreiben? |
|---|---|---|
| macher.md | Macher und Prüfer (Teil 1) | ja |
| pruefer.md | Macher und Prüfer (Teil 2) | nein, nur lesen |
| selbst-pruefer.md | Selbst-Prüfung | ja |
| test-pruefer.md | Test-Loop | ja, nur das Protokoll |
| freigabe-assistent.md | Human in the Loop | ja, nur nach Freigabe |

## So erkennst du den Loop in jeder Datei
- **Kriterium:** Woran wird geprüft?
- **Verbesserung:** Was passiert bei einem Fehler? (immer nur einer je Runde)
- **Stopp:** Wann ist Schluss? (erfüllt, 3 Runden, Angabe fehlt)

## Benutzen
1. Datei nach .claude/agents/ kopieren.
2. Claude neu starten, mit /agents prüfen.
3. Im Skill aufrufen, z. B. „Gib den Entwurf an den Agent pruefer.“

## Aufgabe
Markiere in jeder Datei die drei Teile: Kriterium, Verbesserung, Stopp.
Warum hat pruefer.md kein Write in tools?
