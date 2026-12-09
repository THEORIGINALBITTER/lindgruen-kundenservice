---
name: mail-antwort
description: Ordnet Kundenmails aus eingang/ einer Art zu und schreibt Antwortentwürfe nach den Lindgrün-Regeln. Nutzen bei "Mails bearbeiten", "Postfach abarbeiten", "Antwort schreiben", "Kundenmail beantworten".
---
# Kundenmails beantworten

Für jede Mail in `eingang/` (oder nur die genannte):

1. **Einordnen** in genau eine Art: Termin, Reklamation, Angebot, Rechnung, Notfall, Sonstiges.
2. **Weiterleitung festlegen:**
   - Termin → Disposition
   - Reklamation → Teamleitung Service
   - Angebot → Vertrieb (Besichtigung anbieten)
   - Rechnung → Buchhaltung (Prüfung zusagen, nichts korrigieren)
   - Notfall → Notdienst
3. **Antwort entwerfen** nach den Regeln in CLAUDE.md.
4. **Speichern** als `entwuerfe/<mailname>-antwort.md` in diesem Format:

```
Art: <Art>
Weiter an: <Stelle>
Prüfen: <ja/nein – ja bei Notfall, Reklamation oder Unsicherheit>

Betreff: Re: <Originalbetreff>

<Antworttext>
```

5. Am Ende eine kurze Übersicht als Tabelle: Mail · Art · Weiter an.
6. **Interne Vorbereitung:**
   - Bei Art Angebot: Agent **angebot** erstellt eine Vorbereitung für den Vertrieb.
   - Bei Art Rechnung: Agent **buchhaltung** erstellt eine Prüfnotiz.
   - Speichere das Ergebnis als `intern/<mailname>-intern.md`.
7. Lass danach den Agent **pruefer** alle Entwürfe prüfen und überarbeite, was er mit ❌ markiert.
