# Feldliste Servicepostfach Lindgrün (Tag 6)

Alle Daten sind erfunden. Gib nur JSON mit genau diesen neun Feldern aus.

| Feld | Art | Pflicht | Erlaubte Werte / Regel |
|---|---|---|---|
| kategorie | Text | ja | Termin, Reklamation, Angebot, Rechnung, Sonstiges |
| dringlichkeit | Text | ja | hoch (Wasserschaden, auch tropfendes Wasser; Heizungsausfall), normal (Störung ohne Ausfall), niedrig (Planung, Fragen ohne Zeitdruck) |
| kunde | Text | ja | Name, wie er in der Mail steht |
| kontakt | Text | ja | Telefon, sonst Mailadresse – nur was in der Mail steht |
| adresse | Text | nein | wie in der Mail, sonst null; fehlt sie, „Adresse“ in fehlende_angaben aufnehmen |
| anliegen | Text | ja | ein Satz |
| gewuenschter_termin | Text | nein | wie in der Mail, sonst null |
| rueckruf_noetig | ja/nein | ja | true, wenn für die Bearbeitung Angaben fehlen |
| fehlende_angaben | Liste | ja | was für die Bearbeitung fehlt; nichts fehlt = [] |

Regel: Was nicht in der Mail steht, ist null. Nichts erfinden.
