# Smart-Ring-Auswertung

Prototyp für eine eigene App zu meinem Smart Ring. Er zeigt, wie aus Rohdaten (Puls, Schritte, Bewegung im Minutentakt) Workouts, Kalorien und ein Tagesbudget werden.

**Live ansehen:** https://misradamian-dotcom.github.io/portfolio/projekte/smart-ring-auswertung/

## Was drin ist
- Workout-Erkennung nach Regeln: Puls mindestens 10 Minuten über Ruhepuls + 30, Sportart aus Schrittfrequenz und Bewegungsmuster (Gehen, Laufen, Radfahren, Krafttraining)
- Kalorien aus der Herzrate nach Keytel, bei Krafttraining mit Abschlag
- Grundumsatz nach Mifflin-St Jeor, Tagesbudget mit Defizit
- Zu jedem Workout sieht man die Rohzeilen und die Begründung der Erkennung, dazu CSV-Export

## Wichtig
Die Daten sind **simuliert**. Der Prototyp liest den Ring noch nicht aus. Die Bluetooth-Anbindung ist der nächste Schritt (Protokoll-Test mit einem Python-Skript, dann die App). Das gesamte Konzept steht in meinem Konzeptdokument zur Ring-App.

## Entstehung
Konzept, Rechenregeln und Aufbau stammen von mir. Den Code habe ich mit Claude umgesetzt. Kein Medizinprodukt, die Kalorien sind Schätzungen.
