# CLAUDE.md, Skills, RAG und Agents – der Unterschied

Die vier Begriffe beantworten jeweils eine andere Frage.

| Begriff | Frage | Lindgrün-Beispiel | Wird geladen … |
|---|---|---|---|
| **CLAUDE.md** | Was gilt **immer**? | „Kunden in der Sie-Form ansprechen. Antworte nur aus wissen/.“ | bei jedem Start, komplett |
| **Skill** | **Wie** macht man eine bestimmte Aufgabe? | `mail-antworten`: Mail einordnen, Antwort entwerfen, speichern | nur wenn die Aufgabe passt |
| **RAG / wissen/** | **Was** stimmt? (Fakten) | Preisliste: Wärmepumpe 199 € | nur die passende Stelle, bei Bedarf |
| **Agent** | **Wer** erledigt oder prüft es? | `pruefer`: liest die Entwürfe und prüft die Regeln, darf nichts ändern | als eigener Helfer mit eigenem Auftrag |

## Als Firma vorgestellt

| Begriff | In der Firma | Ablage |
|---|---|---|
| CLAUDE.md | Hausordnung am schwarzen Brett, die jeder kennt | `CLAUDE.md` |
| Skills | Arbeitsanleitungen im Schrank, man holt die passende heraus | `.claude/skills/<name>/SKILL.md` |
| RAG / wissen/ | Archiv mit den Fakten, in dem man nachschlägt | `wissen/` |
| Agents | Kollegen, denen man einen Auftrag gibt | `.claude/agents/<name>.md` |

## Ein Ablauf, in dem alle vier vorkommen

Kundin fragt: „Was kostet die Wartung meiner Wärmepumpe?“

| Schritt | Wer | Was passiert |
|---|---|---|
| 1 | CLAUDE.md | Siezen, nur aus `wissen/` antworten, Quelle nennen |
| 2 | Skill `mail-antworten` | gibt vor, wie die Antwort aufgebaut wird |
| 3 | RAG | schlägt in der Preisliste nach und findet 199 € |
| 4 | Agent `pruefer` | kontrolliert: Stimmt der Preis? Ist der Ton richtig? |

## Typische Verwechslungen

| Frage | Antwort |
|---|---|
| Preise in die CLAUDE.md? | Nein. Preise ändern sich und gehören nach `wissen/`. In der CLAUDE.md steht nur: „Preise aus wissen/ nehmen.“ |
| Arbeitsabläufe nach wissen/? | Nein. Eine Schrittfolge ist ein Skill. Das ist die Falle von Folie 18. |
| Skill oder Agent? | Ein Skill ist eine Anleitung, die Claude selbst befolgt. Ein Agent ist ein eigener Helfer, der den Auftrag getrennt erledigt. |

## Merksatz

**Regeln in die CLAUDE.md, Abläufe in Skills, Fakten nach `wissen/`, Rollen in Agents.**
