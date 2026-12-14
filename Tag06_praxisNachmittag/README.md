# Tag 6 · Praxis am Nachmittag

Von der Kundenmail zum Dashboard, am Beispiel Lindgrün Haustechnik. Alle Daten sind erfunden.

## [⬇ ZIP herunterladen](https://github.com/THEORIGINALBITTER/lindgruen-kundenservice/raw/main/Tag06_praxisNachmittag/Tag06_praxisNachmittag.zip)

## So startest du

1. **ZIP entpacken.** Windows: Rechtsklick, dann „Alle extrahieren“. Mac: Doppelklick.
2. **Ordner `lindgruen-tag06` öffnen.**
3. **Doppelklick auf `index.html`.** Das Dashboard öffnet sich im Browser.

Du musst nichts installieren.

## Was du siehst

| Ansicht | Inhalt |
|---|---|
| Dashboard | Alle Fälle mit Zahlen, Filtern und Antworten |
| So funktioniert es | Schaubild: Klick auf einen Kasten zeigt die echte Datei |
| Ohne JSON | Dieselbe Mail einmal mit und einmal ohne JSON |
| Warum kein Skill? | Wann CLAUDE.md reicht und wann Skill oder Agent nötig sind, mit Selbsttest |
| Heute gelernt | Die fünf Schritte des Tages und warum JSON auch in Zukunft nützt |
| Ordnersystem | Wo JSON, Skills und Agenten liegen, zum Anklicken |

## Zusatz: Python 3 installieren

**Brauchst du das?** Zum Ansehen nicht, dafür reicht der Doppelklick auf `index.html`. Python brauchst du nur, wenn du Mails oder Dateien änderst und das Dashboard danach neu bauen willst. Python ist kostenlos, du installierst es nur einmal.

### Windows

1. Öffne [python.org/downloads](https://www.python.org/downloads/).
2. Nimm **nicht** den großen Knopf „Download Python install manager“. Klicke in der Zeile darunter („Or get the standalone installer for …“) auf **Python 3.…**.
3. Öffne die heruntergeladene Datei, sie heißt ungefähr `python-3.15.3-amd64.exe`.
4. **Wichtig:** Setze unten im Fenster den Haken bei **„Add python.exe to PATH“**. Ohne den Haken findet Windows Python später nicht.
5. Klicke auf **„Install Now“** und warte, bis „Setup was successful“ erscheint. Dann „Close“.

**Prüfen, ob es geklappt hat:** Windows-Taste drücken, `cmd` tippen, Enter. Dann eingeben:

```
python --version
```

Erscheint `Python 3.` und eine Nummer, ist alles gut.

### Mac

1. Öffne [python.org/downloads](https://www.python.org/downloads/).
2. Klicke auf den Knopf **„Download Python 3.…“**.
3. Öffne die heruntergeladene Datei, sie heißt ungefähr `python-3.15.3-macos11.pkg`.
4. Klicke dich mit **„Fortfahren“** durch, stimme der Lizenz zu und klicke auf **„Installieren“**. Dein Mac fragt nach deinem Passwort, das ist normal.

**Prüfen, ob es geklappt hat:** Cmd + Leertaste drücken, `Terminal` tippen, Enter. Dann eingeben:

```
python3 --version
```

Erscheint `Python 3.` und eine Nummer, ist alles gut.

## Dashboard neu bauen

| | Doppelklick auf |
|---|---|
| **Windows** | `start-windows.bat` |
| **Mac** | `start-mac.command` |

Es öffnen sich zwei Fenster: ein Fenster mit Text und dein Browser mit dem Dashboard. Das Textfenster ist der Motor, lass es offen, solange du arbeitest. Bist du fertig, schließe einfach beide Fenster.

### Wenn etwas nicht klappt

| Problem | Lösung |
|---|---|
| Windows: „Der Computer wurde durch Windows geschützt“ | „Weitere Informationen“, dann „Trotzdem ausführen“ |
| Mac: Datei kann nicht geöffnet werden | Systemeinstellungen → „Datenschutz & Sicherheit“ → nach unten scrollen → „Dennoch öffnen“ |
| „Python 3 fehlt“ | Python wie oben installieren. Unter Windows oft die Ursache: Der Haken bei „Add python.exe to PATH“ fehlte. Dann das Installationsprogramm noch einmal starten. |
| Es klappt trotzdem nicht | Doppelklick auf `index.html`, das geht immer |

Der Ordner [`lindgruen-tag06`](lindgruen-tag06) zeigt dieselben Dateien wie die ZIP, zum Ansehen auf GitHub.
