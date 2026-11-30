Aufteilung Projektarbeit Online Casino

Jonas = main.py + daten.py

Ruben = konto.py

Gian = roulette.py

Noah = auswertung.py


Aufbau: Als (Rolle) möchte ich (Capability), damit (Benefit). 

Projektmitglieder: Jonas Ruf, Ruben Macartney, Gian von Dach, Noah Schenker 

Rollen 

Rolle 

Beschreibung 

Besucher 

Hat das Programm gestartet, ist aber noch nicht eingeloggt. 

Spieler 

Hat ein Konto, ist eingeloggt und spielt Roulette. 

US01 – Startmenü 

Als Besucher möchte ich beim Start ein Menü sehen, in dem ich mich registrieren, einloggen oder das Programm beenden kann, damit ich weiss, was ich machen kann. 

Akzeptanzkriterien: 

Das Startmenü zeigt die Optionen 1) Registrieren, 2) Login und 3) Beenden. 

Ich wähle eine Option, indem ich die Nummer eingebe. 

Bei 3 erscheint "Auf Wiedersehen!" und das Programm wird beendet. 

Bei einer falschen Eingabe (z. B. "5" oder "abc") erscheint "Ungültige Eingabe" und das Menü wird nochmals angezeigt. 

US02 – Registrieren 

Als Besucher möchte ich mich mit Benutzername und Passwort registrieren, damit ich ein eigenes Spielerkonto habe. 

Akzeptanzkriterien: 

Der Benutzername darf nicht leer sein. 

Der Benutzername darf nur einmal vorkommen. Gross- und Kleinschreibung spielt keine Rolle ("Ruben" und "ruben" gelten als gleicher Name). 

Ist der Name schon vergeben, erscheint "Benutzername existiert bereits". 

Das Passwort muss mindestens 6 Zeichen lang sein. Gibt man z. B. "abc12" (5 Zeichen) ein, erscheint "Passwort zu kurz" und man muss es nochmals eingeben. 

Jedes neue Konto bekommt genau CHF 100 Startguthaben. 

Wenn alles stimmt, erscheint "Konto erstellt" und ich komme zurück ins Startmenü. 

US03 – Login 

Als Spieler möchte ich mich mit Benutzername und Passwort einloggen, damit ich auf mein Konto und mein Guthaben zugreifen kann. 

Akzeptanzkriterien: 

Mit richtigen Daten komme ich ins Hauptmenü und sehe meinen Namen und mein Guthaben. 

Beim Benutzernamen ist Gross-/Kleinschreibung egal, beim Passwort nicht. 

Bei falschem Benutzernamen oder Passwort erscheint "Benutzername oder Passwort falsch" und ich werde nicht eingeloggt. 

Danach kann ich es nochmals versuchen. 

Mein Guthaben ist nach dem Login gleich wie beim letzten Mal. Habe ich z. B. mit CHF 40 aufgehört, habe ich nach dem Login CHF 40 und nicht wieder CHF 100. 

US04 – Hauptmenü 

Als eingeloggter Spieler möchte ich ein Hauptmenü sehen, damit ich weiss, was ich machen kann. 

Akzeptanzkriterien: 

Das Hauptmenü wird nach dem Login angezeigt. 

Oben steht mein aktuelles Guthaben, z. B. "Guthaben: CHF 100". 

Es gibt die Optionen 1) Roulette spielen, 2) Statistik anzeigen und 3) Ausloggen. 

Bei 3 werde ich ausgeloggt und komme zurück ins Startmenü. 

Bei einer falschen Eingabe (z. B. "7" oder "abc") erscheint "Ungültige Eingabe" und das Menü wird nochmals angezeigt. 

Nach einer Runde Roulette oder nach der Statistik komme ich wieder ins Hauptmenü. 

US05 – Mehrere Wetten pro Runde 

Als Spieler möchte ich in einer Runde mehrere Wetten setzen können, damit ich mehrere Chancen auf einen Gewinn habe. 

Akzeptanzkriterien: 

Ich kann in einer Runde so viele Wetten setzen, wie ich will, z. B. CHF 10 auf die Zahl 6 und CHF 25 auf Rot. 

Nach jeder Wette sehe ich alle meine Wetten von dieser Runde und wie viel Guthaben ich noch zur Verfügung habe. 

Ich kann wählen: weitere Wette setzen, drehen oder abbrechen. 

Wenn ich drehen will, ohne eine Wette gesetzt zu haben, erscheint "Keine Wette gesetzt". 

Wenn ich abbreche, werden alle Wetten dieser Runde gelöscht und mein Guthaben bleibt gleich. 

US06 – Einsatz eingeben 

Als Spieler möchte ich, dass mein Einsatz geprüft wird, damit ich nicht mehr setzen kann, als ich habe. 

Akzeptanzkriterien: 

Der Einsatz muss eine ganze Zahl sein (z. B. 10, nicht 7.5). 

Der Mindesteinsatz ist CHF 5 pro Wette. 

Alle Einsätze einer Runde zusammen dürfen nicht höher als mein Guthaben sein. 

Beispiel: Ich habe CHF 100 und schon CHF 35 gesetzt. Setze ich jetzt CHF 70, erscheint "Nicht genug Guthaben". CHF 65 wäre noch erlaubt. 

Bei "4", "0", "-10", "7.5" oder "abc" erscheint "Ungültiger Einsatz" und ich muss den Einsatz nochmals eingeben. 

US07 – Auf eine Zahl setzen 

Als Spieler möchte ich auf eine einzelne Zahl setzen, damit ich auf einen hohen Gewinn spielen kann. 

Akzeptanzkriterien: 

Ich kann nur Zahlen von 0 bis 36 wählen. 

Bei "37", "45", "-1" oder "abc" erscheint "Ungültige Zahl" und ich muss die Zahl nochmals eingeben. 

Fällt meine Zahl, bekomme ich das 35-fache meines Einsatzes und meinen Einsatz zurück. 

Beispiel: CHF 10 auf die Zahl 17 und es fällt die 17. Ich bekomme CHF 360 zurück. 

US08 – Auf Farbe oder Gerade/Ungerade setzen 

Als Spieler möchte ich auf Rot/Schwarz oder Gerade/Ungerade setzen, damit ich eine höhere Gewinnchance habe. 

Akzeptanzkriterien: 

Ich kann zwischen "rot", "schwarz", "gerade" und "ungerade" wählen. 

Bei einer anderen Eingabe (z. B. "grün" oder "blau") erscheint "Ungültige Eingabe". 

Rote Zahlen sind: 1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36. Alle anderen Zahlen ausser 0 sind schwarz. 

Wenn ich gewinne, bekomme ich den doppelten Einsatz zurück (CHF 10 Einsatz ergibt CHF 20). 

Fällt die 0, verliere ich den Einsatz, weil die 0 weder rot/schwarz noch gerade/ungerade ist. 

US09 – Roulette drehen und Ergebnis sehen 

Als Spieler möchte ich das Roulette drehen und sehen, welche Zahl gefallen ist, damit ich weiss, ob ich gewonnen oder verloren habe. 

Akzeptanzkriterien: 

Die Zahl ist zufällig zwischen 0 und 36. 

Die Zahl wird mit der Farbe angezeigt, z. B. "14 (Rot)" oder "0 (Grün)". 

Für jede Wette steht, ob sie gewonnen oder verloren hat. 

Danach wird das neue Guthaben angezeigt. 

Beispiel: Ich habe CHF 100 und setze CHF 10 auf die Zahl 6, CHF 25 auf Rot und CHF 35 auf die Zahl 14 (zusammen CHF 70). Es fällt die 14 (Rot). Die Zahl 6 verliert, Rot gibt CHF 50 und die Zahl 14 gibt CHF 1260. Das neue Guthaben ist CHF 1340. 

Bei den gleichen Wetten fällt die 0. Alle Wetten verlieren und das neue Guthaben ist CHF 30. 

US10 – Statistik anzeigen 

Als Spieler möchte ich meine Statistik sehen, damit ich weiss, wie oft ich gewonnen und verloren habe. 

Akzeptanzkriterien: 

Angezeigt werden die Anzahl Spiele, Gewinne und Verluste. 

Eine Drehung zählt als ein Spiel, auch wenn ich mehrere Wetten gesetzt habe. 

Ein Spiel zählt als Gewinn, wenn ich mehr zurückbekomme, als ich gesetzt habe. Sonst ist es ein Verlust. 

Bei einem neuen Konto steht alles auf 0. 

Abgebrochene Runden zählen nicht. 

Die Statistik bleibt auch nach dem Ausloggen gespeichert. 

US11 – Game Over 

Als Spieler möchte ich eine "Game Over"-Meldung bekommen, wenn mein Guthaben nicht mehr reicht, damit ich weiss, dass ich nicht mehr spielen kann. 

Akzeptanzkriterien: 

Game Over ist, wenn mein Guthaben kleiner als CHF 5 ist (Mindesteinsatz). 

Dann erscheint die Meldung "Game Over". 

Mit genau CHF 5 kann ich noch spielen. 

Wenn ich im Hauptmenü Roulette wähle, erscheint wieder "Game Over" und ich kann nicht wetten. 

Statistik anzeigen und Ausloggen funktionieren weiterhin. 

Ich bekomme kein neues Startguthaben. 

US12 – Spielerdaten speichern 

Als Spieler möchte ich, dass meine Daten in einer Datei gespeichert werden, damit sie nach dem Beenden des Programms nicht verloren gehen. 

Akzeptanzkriterien: 

Alle Spieler werden in der Datei "spieler.txt" gespeichert. 

Pro Spieler gibt es eine Zeile: Benutzername;Passwort;Guthaben;Spiele;Gewinne;Verluste 

Beispiel: Ruben;geheim1;100;0;0;0 

Die Datei wird beim Start des Programms gelesen. 

Nach der Registrierung und nach jeder Runde wird die Datei gespeichert. 

Wenn die Datei noch nicht existiert, wird sie neu erstellt und das Programm stürzt nicht ab. 

Wenn eine Zeile fehlerhaft ist (z. B. "Gian;pw1234;abc;0;0;0"), wird sie übersprungen und die anderen Spieler werden trotzdem geladen. 
