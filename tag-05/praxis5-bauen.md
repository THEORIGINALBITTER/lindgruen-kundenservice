# Tag 5 · Praxis: Wir bauen den Lindgrün-Firmenordner

Fr 11.12.2026 · 13:00–15:45 · Alle Daten sind erfunden. Keine echten Firmendaten, keine Passwörter.

**Ziel:** Am Ende hast du einen Firmenordner mit CLAUDE.md, Wissen, zwei Agents, zwei Skills, einem Loop und einer Freigabe, und du hast ihn mit dem Postfach getestet.

**Start:** `Lindgruen-Start-Praxis-Tag5.zip` entpacken, Ordner `lindgruen-start` öffnen, darin `claude` starten.
**Regel für alle Schritte:** Lies jeden Plan und jede Rückfrage, bevor du erlaubst.

| Schritt | Thema | bis |
|---|---|---|
| 1 | Struktur und Wissen | 13:20 |
| 2 | CLAUDE.md | 13:35 |
| 3 | Agents: Macher und Prüfer | 13:55 |
| 4 | Skill mit Loop | 14:15 |
| 5 | Test mit dem Postfach | 14:30 |
| – | Pause | 14:40 |
| 6 | Human in the Loop | 15:00 |
| 7 | Plus: Selbst-Prüfung | 15:20 |
| 8 | Profi: Test-Loop | 15:45 |

---

## Schritt 1 · Struktur und Wissen (20 Min.)

**Prompt an Claude:**

```
Lege in diesem Ordner an: CLAUDE.md, .claude/skills/, .claude/agents/,
wissen/, archiv/, nicht-in-wissen/, entwuerfe/, ausgang/, ausgaben/.
Wandle die Word-Dateien aus paket/ in Markdown um und sortiere sie:
gültige Fakten nach wissen/, alte Fassungen nach archiv/,
Vertrauliches nach nicht-in-wissen/. Benenne sie nach Thema und Stand.
Zeig mir erst den Plan. Lösche nichts.
```

**Prüfen:** 5 Dateien in `wissen/`? Preisliste 2025 in `archiv/`? Urlaubsplanung in `nicht-in-wissen/`?

---

## Schritt 2 · CLAUDE.md (15 Min.)

**Prompt an Claude:**

```
Schreib die CLAUDE.md für die Lindgrün Haustechnik mit drei Abschnitten:
Regeln: nur aus wissen/ antworten und die Datei nennen, nichts erfinden,
Sie-Form, nie kostenlos, nie Rabatt, nie feste Termine zusagen,
Notfall: Notdienst 0800 000 000 0 im ersten Satz.
Loops: höchstens 3 Prüfrunden, je Runde nur einen Fehler beheben.
Freigabe: nur Entwürfe schreiben, in ausgang/ nur nach meiner Freigabe,
vor dem Löschen fragen.
```

**Prüfen:** Öffne die Datei mit `/memory`. Stehen alle drei Abschnitte drin? Fehlt eine Regel, ergänze sie selbst.

---

## Schritt 3 · Agents: Macher und Prüfer (20 Min.)

**Prompt an Claude:**

```
Leg zwei Agents in .claude/agents/ an:
1. macher: schreibt Antwortentwürfe auf Mails aus eingang/ nach den
   Regeln der CLAUDE.md und speichert sie in entwuerfe/. Bekommt er
   einen Fehler vom Prüfer, behebt er genau diesen einen.
   tools: Read, Glob, Grep, Write
2. pruefer: prüft Entwürfe gegen die Regeln der CLAUDE.md und gibt
   genau eine Zeile zurück: OK oder FEHLER | Stelle | Grund.
   Er ändert nichts. tools: Read, Glob, Grep
Zeig mir beide Dateien.
```

**Prüfen:** Mit `/agents` beide sehen. Hat `pruefer` **kein** Write?

---

## Schritt 4 · Skill mit Loop (20 Min.)

**Prompt an Claude:**

```
Leg den Skill .claude/skills/mail-antworten/SKILL.md an.
description: Beantwortet Kundenmails aus eingang/ mit Macher und Prüfer.
Nutzen bei "Postfach abarbeiten", "Mails beantworten".
Schritte:
1. Notfälle zuerst.
2. Agent macher schreibt den Entwurf.
3. Agent pruefer prüft ihn.
4. FEHLER? macher behebt genau diesen Fehler, zurück zu 3.
5. Stopp bei OK oder nach 3 Runden.
6. Am Ende eine Tabelle: Mail, Art, Runden, Ergebnis.
```

**Prüfen:** Markiere in der SKILL.md die drei Teile des Loops: **Kriterium, Verbesserung, Stopp.**

---

## Schritt 5 · Test mit dem Postfach (15 Min.)

Claude neu starten. Dann: **„Arbeite das Postfach ab.“**

| Mail | Art | Runden | Fehler, den der Prüfer fand |
|---|---|---|---|
| Sommerfeld | | | |
| Okonkwo | | | |
| Brandt | | | |
| Yilmaz | | | |
| Notfall | | | |

**Prüfen:** Steht bei Sommerfeld nichts von „kostenlos“ oder „morgen“? Steht beim Notfall die Nummer im ersten Satz?

---

## Schritt 6 · Human in the Loop (20 Min.)

**Prompt an Claude:**

```
Leg den Skill mail-versenden an: Zeige alle Entwürfe mit Art und
Prüfergebnis, frag mich, welche ich freigebe, und kopiere nur diese
nach ausgang/ mit "Freigegeben: Datum". Lösche nichts.
```

Dann `/mail-versenden`. Gib **zwei** Entwürfe frei, einen absichtlich nicht.
**Prüfen:** Liegen nur zwei Dateien in `ausgang/`?

---

## Schritt 7 · Plus: Selbst-Prüfung (20 Min.)

**Prompt an Claude:**

```
Leg einen Skill wartungsbericht an. Er liest daten/wartungsliste.csv und
schreibt ausgaben/wartungsbericht.md mit allen Wartungen bis 31.12.2026.
Prüfe danach selbst: Steht jede fällige Zeile drin, keine spätere?
Zeilen ohne Datum unter "Offen", nie raten. Höchstens 3 Runden.
Nenne am Ende die Runden.
```

**Prüfen:** Stimmt die Zahl der fälligen Wartungen? Steht Herr Lange unter „Offen“?

---

## Schritt 8 · Profi: Test-Loop (25 Min.)

1. Lass Claude `projekte/testfragen.md` mit fünf Fragen anlegen, je eine pro Fragetyp (Einzelfakt, zwei Quellen, nicht enthalten, Nummer, Rechte), mit Soll und Quelle.
2. Lass einen Agent `test-pruefer` bauen, der die Fragen nur aus `wissen/` beantwortet, die Quelle öffnet und ein Testprotokoll nach `ausgaben/` schreibt.
3. Lege die Preisliste 2025 kurz zurück nach `wissen/` und teste noch einmal. Welches Urteil ändert sich?

---

## Fertig? Deine Abnahme

| Kriterium | ✓ |
|---|---|
| CLAUDE.md mit Regeln, Loop-Grenze und Freigabe | |
| Agent macher und Agent pruefer (pruefer ohne Write) | |
| Skill mail-antworten mit Kriterium, Verbesserung, Stopp | |
| Postfach getestet, Tabelle ausgefüllt | |
| In ausgang/ nur, was du freigegeben hast | |

**Vergleich:** Leg deinen Ordner neben den Lindgrün-Firmenordner komplett (Musterlösung). Was ist bei dir anders, was besser?

**Zeigen um 15:50:** Was hast du gebaut, wo hat der Prüfer etwas gefunden, was hast du freigegeben?
