# Bewerbungs-Generator

Ein kleines Python-Tool, das aus einem Profil und einer Stellenbeschreibung passende Bewerbungsunterlagen erzeugt: Lebenslauf (PDF), Anschreiben (PDF) und einen Mailtext.

## Warum ich es gebaut habe

Ich suche ein Praxissemester und schreibe deshalb viele Bewerbungen. Jede soll zur Stelle passen, aber ich wollte nicht jedes Mal Lebenslauf und Anschreiben von Hand umbauen. Gleichzeitig soll keine Bewerbung nach Massenversand klingen. Das Tool nimmt mir die Fleißarbeit ab, die Entscheidung und die Prüfung vor dem Senden bleiben bei mir.

## Die Idee

Jede Bewerbung braucht dieselben Bausteine, aber in anderer Gewichtung. Statt jedes Mal alles von Hand umzubauen, trennt das Tool Inhalt und Layout:

- `profil.json`: alles über mich, jeder Punkt mit Tags (zum Beispiel `ki`, `prozesse`, `excel`)
- `stelle.json`: Firma, Ansprechpartner, Startdatum, Schlagworte der Stelle und ein paar Textbausteine
- `generator.py`: wählt die Punkte aus, deren Tags zu den Schlagworten der Stelle passen, sortiert sie nach Treffern und setzt daraus die PDFs

Punkte ohne Treffer fallen weg. So bleibt der Lebenslauf kurz und passt zur Stelle.

## Benutzung

```
pip install -r requirements.txt
python generator.py --profil beispiel/profil.json --stelle beispiel/stelle.json --out ausgabe
```

Im Ordner `beispiel/ergebnis` liegt ein fertiges Beispiel mit erfundenen Daten (Max Mustermann).

## Wie ich es einsetze

1. Ich gebe Claude eine Stellenanzeige.
2. Claude liest sie und füllt `stelle.json` aus (Schlagworte, Textbausteine).
3. Das Skript erzeugt die PDFs und den Mailtext.
4. Über die Gmail-Anbindung legt Claude die Mail als Entwurf an. Gesendet wird erst nach meinem Ok.

**Mein Anteil:** Idee, Aufbau (Profil mit Tags statt fester Texte), Auswahl der Inhalte und Prüfung jeder Bewerbung vor dem Senden.
**Anteil der KI:** Code und das Ausfüllen der Stellen-Datei aus der Anzeige.

## Grenzen

Das Layout ist bewusst schlicht, und die Auswahl über Tags ist einfach gehalten. Ein nächster Schritt wäre, die Schlagworte automatisch aus der Anzeige zu ziehen und die Textbausteine stärker an die Stelle anzupassen.
