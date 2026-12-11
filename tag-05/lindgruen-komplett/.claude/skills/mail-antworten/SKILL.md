---
name: mail-antworten
description: Beantwortet Kundenmails aus eingang/ mit Macher und Prüfer in höchstens drei Runden. Nutzen bei "Postfach abarbeiten", "Mails beantworten", "Kundenmail".
---
# Kundenmails beantworten (Loop: Macher und Prüfer)

Für jede Mail in eingang/, die noch keinen Entwurf in entwuerfe/ hat:

1. Notfälle zuerst bearbeiten.
2. Agent **macher** schreibt den Entwurf.
3. Agent **pruefer** prüft ihn.
4. FEHLER? macher behebt genau diesen Fehler. Zurück zu 3.
5. Stopp, wenn OK oder nach 3 Runden. Nach 3 Runden ohne OK: oben „Prüfen: ja – nicht bestanden“.
6. Verschiebe die bearbeitete Mail nach eingang/erledigt/.

Am Ende eine Tabelle: Mail · Art · Runden · Ergebnis.
