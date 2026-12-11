---
name: wissen-testen
description: Stellt die Testfragen aus projekte/testfragen.md, beantwortet sie nur aus wissen/ mit Quelle, prüft die Quelle selbst und schreibt ein Testprotokoll nach ausgaben/. Nutzen bei "Wissen testen", "Testprotokoll", "Testfragen durchgehen".
---
# Wissen testen (Loop: Test-Loop)

Nutze dafür den Agent **test-pruefer**. Jede Quelle prüft zusätzlich der Agent **quellen-pruefer**.

1. Lies `projekte/testfragen.md`.
2. Beantworte jede Frage nur aus `wissen/`, mit Datei als Quelle. Steht nichts drin, antworte „steht nicht drin“.
3. Gib jede Antwort an den Subagent **quellen-pruefer**. Er öffnet die Quelle und urteilt.
4. Vergleiche mit „Soll mit Quelle“ und urteile: belegt, nicht belegt, widersprüchlich, falsch oder veraltet.
5. Schreibe `ausgaben/testprotokoll-<JJJJ-MM-TT>.md`:

| Frage | Soll | Ist | Quelle | Quelle geprüft | Urteil |
|---|---|---|---|---|---|

6. Gibt es schon ein älteres Protokoll in ausgaben/, nenne darunter, welche Urteile sich geändert haben.
