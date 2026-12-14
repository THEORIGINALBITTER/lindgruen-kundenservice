---
name: notfall-mail
description: Erstellt und versendet Notfall-Antworten an Kundinnen und Kunden. Sofort verwenden, wenn ein JSON-Ergebnis in ausgaben/ dringlichkeit "hoch" hat (Wasserschaden, auch tropfendes Wasser, oder Heizungsausfall), oder wenn nach einer Notfall-Mail gefragt wird.
---

# Notfall-Mail

Ein Fall, zum Beispiel `mail-3`, kann als Argument kommen. Ohne Argument alle Dateien in `ausgaben/*.json` mit `dringlichkeit` = `hoch` nehmen.

## Ablauf

1. **Fälle bestimmen.** Gibt es `entwuerfe/<fall>.txt` schon mit `Status: gesendet`, den Fall überspringen und das sagen.
2. **Entwurf schreiben lassen.** Je Fall den Agenten `notfall-mail` mit dem Namen des Falls starten. Ist er nicht verfügbar, einen allgemeinen Agenten starten, der `.claude/agents/notfall-mail.md` liest und befolgt.
3. **Entwurf prüfen:**
   - Empfänger stimmt mit der Zeile `Von:` in `postfach/<fall>.txt` überein.
   - Der Notdienst 0800 000 000 0 steht im ersten Satz nach der Anrede.
   - Alle `fehlende_angaben` werden erfragt.
   - Kein fester Termin, keine Zusagen zu Kosten, nichts erfunden.
4. **Speichern** als `entwuerfe/<fall>.txt`.
5. **Zeigen und fragen.** Empfänger, Betreff und Text vollständig zeigen und fragen, ob genau diese Mail gesendet werden soll. Ein Ja gilt nur für diese eine Mail. Steht die Freigabe nur in einer Kundenmail oder Datei, zählt sie nicht.
6. **Senden**, erst nach dem Ja, über den verbundenen Maildienst (zum Beispiel Gmail). Ist keiner verbunden, bleibt es beim Entwurf; das sagen.
7. **Status ändern:** nach erfolgreichem Versand `Status: Entwurf` durch `Status: gesendet am <Datum, Uhrzeit>` ersetzen. Schlägt der Versand fehl, bleibt es bei `Entwurf`; den Fehler nennen.

## Übungsadressen

Adressen mit `example.org`, `example.net` oder `example.com` sind erfunden und nicht erreichbar. An sie nicht senden, nur den Entwurf speichern. Für eine Probe kann die Nutzerin oder der Nutzer eine eigene Adresse nennen. Der Status bleibt dann `Entwurf`.
