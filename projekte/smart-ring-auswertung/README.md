# Smart-Ring-Auswertung

Auswertung aus meiner eigenen Smart-Ring-App. Sie zeigt, wie aus Rohdaten (Puls, Schritte, Bewegung im Minutentakt) Workouts, Kalorien und ein Tagesbudget werden.

**Live ansehen:** https://misradamian-dotcom.github.io/portfolio/projekte/smart-ring-auswertung/

## Warum ich es gebaut habe

Die App des Herstellers fand ich unübersichtlich und schlecht gestaltet, und der Ring kann mehr, als sie zeigt. Ich wollte alles, was der Ring misst, lesbar sehen, daraus Workouts erkennen und Kalorien schätzen und ein Tagesbudget bekommen. Die Daten sollten dabei auf meinem Handy bleiben und nicht in einer fremden Cloud landen.

## Was drin ist
- Workout-Erkennung nach Regeln: Puls mindestens 10 Minuten über Ruhepuls + 30, Sportart aus Schrittfrequenz und Bewegungsmuster (Gehen, Laufen, Radfahren, Krafttraining)
- Kalorien aus der Herzrate nach Keytel, bei Krafttraining mit Abschlag
- Grundumsatz nach Mifflin-St Jeor, Tagesbudget mit Defizit
- Zu jedem Workout sieht man die Rohzeilen und die Begründung der Erkennung, dazu CSV-Export

## Wichtig
Die Daten in der Demo sind **simuliert**, im selben Format wie die Rohdaten meines Rings. Ich habe mit dem Ring eine Bluetooth-Verbindung hergestellt, die Rohdaten ausgelesen und daraus meine eigene App gebaut. Meine echten Messwerte zeige ich aus privaten Gründen nicht, deshalb gibt es hier die Simulation. Der Ring ist aktuell nicht mehr im Einsatz.

## Entstehung
Konzept, Rechenregeln und Aufbau stammen von mir. Den Code dieser Demo habe ich mit Claude umgesetzt. Kein Medizinprodukt, die Kalorien sind Schätzungen.
