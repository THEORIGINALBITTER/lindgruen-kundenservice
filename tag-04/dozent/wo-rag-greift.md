# Wo kommt RAG zum Tragen?

RAG kommt **nur beim Nachschlagen in `wissen/`** zum Tragen. Alles andere funktioniert anders.

| Teil | Wie kommt es zu Claude? | Ist das RAG? |
|---|---|---|
| **CLAUDE.md** | wird bei jedem Start **komplett** gelesen | nein, sie ist immer da |
| **Skill** | wird geladen, wenn die **Aufgabe** zur Beschreibung passt | nein, das ist eine Auswahl nach Aufgabe |
| **wissen/** | Claude **sucht** die passende Datei und Stelle zur **Frage** | **ja, das ist RAG** |
| **ausgaben/** | dort **schreibt** Claude hinein | nein |

## Beispiel: Angebot für Familie Berg

```
Auftrag: „Schreib ein Angebot für Familie Berg, Wärmepumpe.“

1. CLAUDE.md          → ist schon da (Siezen, nichts ohne Freigabe)
2. Skill wird geladen → „Kunde prüfen, Preis holen, Entwurf schreiben“
3. „Preis holen“      → Claude sucht in wissen/          ← HIER IST RAG
                         findet: preisliste-wartung-2026, W-WP, 199 €
4. Entwurf schreiben  → Vorlage ausfüllen
5. Speichern          → ausgaben/angebot-berg.docx
```

RAG ist **ein Schritt mitten im Ablauf**: der Moment, in dem Claude einen Fakt braucht und ihn im Ordner sucht.

## Auch ohne Skill greift RAG

| Frage | Nachschlagen? | RAG? |
|---|---|---|
| „Was kostet W-OEL?“ | ja, in `wissen/` | ja |
| „Wann kommt der Notdienst?“ | ja, in `wissen/` | ja |
| „Schreib das freundlicher um.“ | nein | nein |

## Was gehört wohin? (Beispiel Angebot)

| Was | Wohin | Warum |
|---|---|---|
| **Preise** (W-WP 199 €) | `wissen/preisliste-wartung-2026.md` | Das ist ein Fakt |
| **Wie man ein Angebot schreibt** | `.claude/skills/angebot-schreiben/SKILL.md` | Das ist ein Ablauf |
| **Angebots-Vorlage** | `.claude/skills/angebot-schreiben/vorlagen/` | Gehört zum Ablauf |
| **Fertiges Angebot** | `ausgaben/angebot-berg.docx` | Das ist ein Ergebnis |
| **„Nie ohne Freigabe senden“** | `CLAUDE.md` | Gilt immer |

## Merksatz

**Immer wenn Claude einen Fakt aus euren Dokumenten braucht, schlägt es nach. Dieses Nachschlagen ist RAG.**
