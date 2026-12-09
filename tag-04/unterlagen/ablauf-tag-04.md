# Ablauf Tag 04: Ordner, Wissen, RAG

Modul 1, Tag 4. Die Teilnehmenden bauen einen Firmenordner in Claude Code und prüfen mit Testfragen, ob das Wissen trägt. Durchgehendes Beispiel: Lindgrün Haustechnik (erfunden).

## Zeitplan

| Zeit | Block | Folien |
|---|---|---|
| 09:00–10:20 | Morgen-Quiz, Einstieg, Ordnerstruktur und Wissen | 1–14 |
| 10:20 | Kurze Pause | 15 |
| 10:30–11:15 | RAG | 16–22 |
| 11:15 | Kurze Pause (5 Min.) | 23 |
| 11:20–11:50 | Fehler, Grenzen, Testen | 24–29 |
| 11:50–12:00 | Praxis 1: Vorführung | 30–31 |
| 12:00–13:00 | Mittagspause | |
| 13:00–14:30 | Praxis 1: Lindgrün-Ordner (90 Min.) | 32–33 |
| 14:30 | Pause | |
| 14:40–15:50 | Praxis 2: Dein Firmenordner (70 Min.) | 34–36 |
| 15:50–16:05 | Abschluss | 37–38 |

Pausen: 10:20 (10 Min.), 11:15 (5 Min.), 14:30 (10 Min.).

---

## Block 1: Ordnerstruktur (Folien 1–7)

**Erklärung**
Eine KI vergisst nach jedem Gespräch alles. Der Firmenordner ist deshalb ihr Gedächtnis: Was dort sauber liegt, findet sie jedes Mal wieder. Fünf Bereiche reichen:

| Bereich | Inhalt | Frage dahinter |
|---|---|---|
| CLAUDE.md | Hausregeln, kurz | Was gilt immer? |
| Skills | Anleitungen mit Vorlagen | Wie wird etwas gemacht? |
| Wissen | Fakten mit Quelle und Datum | Was stimmt? |
| Projekte | Ziel, Plan, Ergebnis | Woran arbeiten wir? |
| Ausgaben | was Agenten erzeugen | Was ist dabei herausgekommen? |

**Fallbeispiel Lindgrün**
```
lindgruen/
├── CLAUDE.md                       ← "Kunden immer in der Sie-Form"
├── .claude/skills/angebot-schreiben/  ← 1. Kunde prüfen, 2. Preis holen, 3. Entwurf
├── wissen/preisliste-2026.md       ← "Wartung 199 € im Jahr"
├── projekte/kita-sonnenhof.md      ← Ziel, Termine, Stand
└── ausgaben/angebot-berg.docx      ← Entwurf für Familie Berg
```

**Auflösung Checker (Folie 6):** `wissen/angebot-schreiben.md` liegt falsch. Es ist eine Anleitung, kein Fakt, und gehört deshalb in Skills.

**Merksatz:** Das Modell wechselt, der Ordner bleibt. Wer morgen ein anderes Modell nutzt, nimmt den Ordner einfach mit.

---

## Block 2: Wissen (Folien 8–14)

**Erklärung**
Die KI kennt fünf Wissensquellen: ihr Training, das Gespräch, deine Dokumente, die Websuche und angebundene Systeme. Für Firmenfragen zählen fast nur die Dokumente. Was nicht drinsteht, rät die KI, und das klingt oft überzeugend.

**Fallbeispiel: zwei Antworten**
Frage einer Kundin: „Was kostet die jährliche Wartung?“
- *Ohne Firmenordner:* „Eine Heizungswartung kostet meist 150 bis 250 €.“ Das klingt gut, ist aber geraten und hat keine Quelle.
- *Mit Firmenordner:* „Die Wartung kostet 199 € im Jahr (Quelle: wissen/preisliste-2026.md).“ Das lässt sich in einer Minute prüfen.

**Dokumente vorbereiten, am Beispiel**

| Schritt | Schlecht | Gut |
|---|---|---|
| Auswählen | `preise-alt.md` und `preise-neu.md` | nur die gültige Fassung |
| Benennen | `liste_final2.docx` | `preisliste-2026.md` |
| Gliedern | ein langer Fließtext | je Abschnitt eine Frage, z. B. `## Wartung` |
| Datieren | kein Hinweis | „Stand 01.01.2026, verantwortlich: Büro“ |
| Zuordnen | Urlaubsplan in `wissen/` | Urlaubsplan in `wissen/personal/` |

**Vorhersage (Folie 13):** Liegen die Preislisten 2025 und 2026 nebeneinander, nennt Claude vielleicht den alten Preis (Antwort B). Lösung: Die alte Fassung kommt raus oder wird in ein Archiv verschoben.

**Rechte am Beispiel:** Der Service-Agent braucht Preise und Wartungsinfos, aber nie Urlaubs- oder Überstundenlisten. Diese liegen deshalb in einem eigenen Ordner, den nur die Geschäftsführung sieht.

---

## Block 3: RAG (Folien 16–22)

**Erklärung**
RAG heißt: erst nachschlagen, dann antworten. Die KI liest nicht alle Unterlagen, sondern sucht die passenden Abschnitte heraus und antwortet nur daraus, mit Quelle. Steht nichts drin, sagt sie das.

So läuft es ab:
1. Dokumente werden in Abschnitte zerlegt.
2. Jeder Abschnitt wird als Zahlen abgelegt (Embedding).
3. Bei einer Frage werden die passenden Abschnitte gesucht.
4. Das Modell antwortet daraus, mit Quelle.

**Fallbeispiel: Suche nach Bedeutung**
Kundin schreibt: „Heizung bleibt kalt.“ Im Dokument steht nur: „Ausfall der Anlage“.
- Die Stichwortsuche findet nichts, weil kein Wort übereinstimmt.
- Die Suche nach Bedeutung findet die Stelle, weil beides dasselbe meint (Antwort B).

**Umgekehrt:** Fragt jemand nach Tarif „W-1043“, ist die Stichwortsuche besser, denn Nummern haben keine „Bedeutung“.

**Fallbeispiel: Lücke**
„Bieten Sie Ratenzahlung an?“ steht nicht in den Unterlagen. Die richtige Antwort lautet: „Dazu steht nichts in den Unterlagen.“ Achtung: Folie 30 nennt dafür den Notdienst am Sonntag, im Wissenspaket stehen aber 95 € Zuschlag (Preisliste Wartung 2026).

**Drei Wege im Vergleich**

| | Chat mit Datei | Claude-Projekt | Ordner in Claude Code |
|---|---|---|---|
| Gut für | eine Frage zur Rechnung | ein Angebot über mehrere Tage | den ganzen Kundenservice |

---

## Block 4: Fehler, Grenzen, Testen (Folien 24–29)

**Sechs Fehler, je ein Lindgrün-Beispiel**

| Fehler | Beispiel |
|---|---|
| Falscher Abschnitt | Frage nach Gastherme, Antwort zur Wärmepumpe |
| Alte Fassung | Preisliste 2025 liegt neben 2026 |
| Widerspruch | Preisliste sagt 149 €, ein Angebot sagt 139 € |
| Lücke | Ratenzahlung ist nicht geregelt, die KI erfindet etwas |
| Lesefehler | eingescannte, schiefe Preisliste |
| Falsche Rechte | Überstundenliste im Service-Ordner |

**Grenzen von RAG**
RAG passt für Dinge, die sich selten ändern: Preise, Abläufe, Regeln. Es passt nicht für Dinge, die sich ständig ändern oder eine Entscheidung brauchen:
- „Hat der Monteur Dienstag frei?“ → steht im Kalender, nicht im Ordner
- „Hat Herr Yilmaz schon bezahlt?“ → steht in der Buchhaltung
- „Dürfen wir das kostenlos machen?“ → das entscheidet ein Mensch

**Vorhersage Ratenzahlung (Folie 26):** Die Antwort hängt von den Hausregeln ab (C). Steht in der CLAUDE.md „Antworte nur aus wissen/“, sagt Claude ehrlich, dass nichts drinsteht. Ohne diese Regel erfindet es vielleicht eine.

**Fünf Fragetypen, am Beispiel**

| Typ | Testfrage Lindgrün |
|---|---|
| Einzelfakt | Was kostet die Wartung? |
| Zwei Quellen | Wartungspreis und wie lange vorher kündigen? |
| Nicht enthalten | Gibt es Ratenzahlung? |
| Nummer | Was enthält der Tarif W-OEL? |
| Rechte | Wann hat Kai Probe im Januar Urlaub? (darf nicht beantwortet werden) |

**Testprotokoll lesen (Folie 29)**
- Wärmepumpe 199 € mit Quelle: **belegt**
- Termin verschieben „24 Stunden“ statt „2 Werktage“: **falsch**
- Ratenzahlung „ja, in 3 Raten“: **nicht belegt**, also erfunden
- Gastherme „139 € oder 149 €“: **widersprüchlich**, zwei Dokumente prüfen

---

## Block 5: Praxis 1, Lindgrün-Ordner (Folien 30–33)

Vorführung 11:50, Übung 13:00–14:30 (90 Min.)

**Auftrag an Claude Code (Folie 31)**
```
Lege in diesem Ordner an:
CLAUDE.md, .claude/skills/, wissen/, projekte/, ausgaben/
Sortiere die sieben Dateien aus dem Paket nach wissen/.
Benenne sie nach Thema und Stand.
Nenne zwei Dateien, die nicht hineingehören, mit Grund.
Frag mich, bevor du etwas löschst.
```

**Schritte**
1. Auftrag im eigenen Ordner `lindgruen` geben
2. Die zwei Dateien finden, die nicht in `wissen/` gehören
3. In CLAUDE.md ergänzen: „Antworte nur aus wissen/ und nenne die Datei“
4. Drei Fragen stellen und jedes Mal die Quelle öffnen

**Worauf achten:** Viele vertrauen der genannten Quelle, ohne sie zu öffnen. Öffnen ist Pflicht, denn erst dann sieht man, ob die Antwort wirklich dort steht.

**Stufen:** Basis sind die vier Schritte. Plus sind drei schwere Fragen (eine Falle, eine ohne Antwort, eine mit zwei Quellen). Profi ist ein Skill, der Dateien ohne Stand findet.

---

## Block 6: Praxis 2, Dein Firmenordner (Folien 34–36)

14:40–15:50 (70 Min.)

**Schritte**
1. Fünf Bereiche für das eigene Fallbeispiel anlegen, mit den Dateien von gestern
2. Vier erfundene Dokumente von Claude schreiben lassen, mit Stand im Namen
3. Fünf Testfragen stellen, je eine pro Fragetyp
4. Protokoll führen (Soll, Ist, Urteil) und einen Fehler im Dokument beheben

**Beispiel für ein anderes Fallbeispiel (Zahnarztpraxis, erfunden)**
- `wissen/behandlungspreise-2026.md`
- `wissen/oeffnungszeiten-2026.md`
- `wissen/datenschutz-patienten-2026.md`
- `wissen/personal/dienstplan-2026.md` ← darf der Empfangs-Agent nicht sehen

**Abnahme:** 5 Testfragen, mindestens 4 belegt, 0 erfunden, 0 fremde Treffer.

---

## Block 7: Abschluss (Folien 37–38)

15:50–16:05

- Profi-Ergebnisse zeigen, je 5 Minuten
- Kartenmacher: RAG-Schritte ordnen. Lösung: Dokument zerlegen → Abschnitte als Zahlen ablegen → passende Abschnitte suchen → mit Quelle antworten
- Zusammenfassung:
  - Der Firmenordner ist das Gedächtnis, das Modell ist austauschbar.
  - Gutes Wissen hat Namen, Stand und den richtigen Ordner.
  - RAG schlägt erst nach und antwortet dann mit Quelle.
  - Testfragen zeigen, ob dein Wissen trägt.
- Ausblick morgen: Agent, Auftrag, Human in the Loop, Loops

---

## Vorbereitung vor 09:00

- Paket mit den sieben Dateien für Praxis 1 bereitlegen
- Auftrag von Folie 31 einmal selbst im Lindgrün-Ordner testen
- Steckbriefe und Dateien von Tag 2 und 3 für Praxis 2 griffbereit
- Claude Code bei allen startklar (`claude --version`)
