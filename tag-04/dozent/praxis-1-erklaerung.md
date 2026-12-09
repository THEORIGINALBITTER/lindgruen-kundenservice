# Praxis 1 · Lindgrün-Ordner (Folie 44) – so erkläre ich es

Die Teilnehmenden machen nach, was um 11:50 vorgeführt wurde. Ziel: Am Ende hat jede Person einen sortierten Firmenordner und weiß, ob Claude daraus richtig antwortet.

Download Wissenspaket: https://github.com/THEORIGINALBITTER/lindgruen-kundenservice/raw/main/tag-04/student/Lindgruen-Wissenspaket.zip

## 1. Ordner: „Macht nach, was ich vorhin gezeigt habe.“

- Einen leeren Ordner `lindgruen` anlegen.
- Das Wissenspaket herunterladen, entpacken und die Dateien hineinlegen.
- Claude Code im Ordner starten und den Auftrag von Folie 43 einfügen.
- Den Plan lesen und erst dann „Ja“ sagen.

**Ergebnis:** Die Ordner `wissen/`, `projekte/`, `ausgaben/` usw. existieren, und die Dateien haben neue Namen.

## 2. Prüfen: „Traut Claude nicht blind. Schaut selbst nach.“

Im Paket stecken zwei Dateien, die nicht in den Wissensordner gehören. Die Teilnehmenden sollen selbst herausfinden, welche das sind:

- `Preisliste_Wartung_2025` ist **veraltet**, sonst nennt Claude alte Preise (Gastherme 139 € statt 149 €). Sie kommt nach `archiv/`.
- `Personal_Urlaubsplanung_Januar` ist **vertraulich**, weil sie Urlaub und Überstunden enthält. Sie kommt ganz heraus.

**Frage an die Klasse:** „Hat Claude die beiden auch gefunden, oder habt ihr sie selbst bemerkt?“

## 3. Regel: „Jetzt bringen wir Claude bei, nicht zu raten.“

Mit `/memory` die CLAUDE.md öffnen und diese Zeile ergänzen:

```
Antworte nur aus wissen/ und nenne die Datei.
```

**Warum:** Ohne diese Regel füllt Claude Lücken mit Allgemeinwissen. Mit der Regel muss es sagen, woher die Antwort kommt.

**Schnelltest:** „Bieten Sie Ratenzahlung an?“ Richtig ist: Steht nicht drin.

## 4. Testen: „Glaubt keiner Quelle, die ihr nicht geöffnet habt.“

Drei Fragen stellen und nach jeder Antwort die genannte Datei öffnen. Steht das wirklich dort?

| Frage | Richtige Antwort | Quelle |
|---|---|---|
| Was kostet die Wartung einer Wärmepumpe? | 199 € pro Jahr | preisliste-wartung-2026 |
| Was enthält der Tarif W-OEL? | 179 €, Kessel reinigen, Ölfilter, Abgasmessung | Preisliste und Wartungsumfang |
| Bieten Sie Ratenzahlung an? | Steht nicht drin | – |

**Wichtigster Satz:** „Eine Quelle zu nennen heißt nicht, dass die Antwort stimmt. Erst das Öffnen der Datei beweist es.“

## Der rote Faden

Erst baut Claude den Ordner, dann prüft ihr ihn, dann gebt ihr eine Regel vor, und zum Schluss testet ihr, ob die Regel wirkt.
