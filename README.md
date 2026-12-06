# 🎰 Online Casino – Roulette (Konsole)

Projektarbeit im Modul **Programmieren Grundlagen**, FHNW, BSc BIT.

**Team:** Jonas Ruf, Ruben Macartney, Gian von Dach, Noah Schenker

---

## 📝 Analyse

### Problem

Wer Roulette spielen möchte, braucht ein Casino oder eine Online-Plattform mit echtem Geld. Das Spiel ist so nicht ohne Risiko ausprobierbar. Wer von Hand spielt, verrechnet sich ausserdem leicht bei den Gewinnen, und der Kontostand und die Statistik über mehrere Spielabende gehen verloren.

### Szenario

Das Online Casino löst diesen Teil des Problems: Eine Person startet das Programm, erstellt ein Konto mit Spielgeld (CHF 100 Startguthaben) und spielt Roulette in der Konsole. Das Programm prüft alle Einsätze, berechnet die Gewinne automatisch und speichert Guthaben und Statistik in einer Datei, damit beim nächsten Login alles wieder da ist.

---

## 👤 Rollen

| Rolle | Beschreibung |
|---|---|
| Besucher | Hat das Programm gestartet, ist aber noch nicht eingeloggt. |
| Spieler | Hat ein Konto, ist eingeloggt und spielt Roulette. |

---

## 📖 User Stories

Aufbau: *Als \<Rolle\> möchte ich \<Funktion\>, damit \<Nutzen\>.*

Alle Beträge sind in Schweizer Franken (CHF). Die Beispiele verwenden folgende Roulette-Regeln:

| Wette | Gewinnt, wenn … | Auszahlung (inkl. Einsatz) |
|---|---|---|
| Einzelne Zahl (0–36) | genau diese Zahl fällt | 36 × Einsatz |
| Rot / Schwarz | die gefallene Zahl diese Farbe hat | 2 × Einsatz |
| Gerade / Ungerade | die gefallene Zahl gerade bzw. ungerade ist (nicht 0) | 2 × Einsatz |

Rote Zahlen: 1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36. Alle anderen Zahlen ausser 0 sind schwarz. Die 0 ist grün.

### US01: Startmenü

Als Besucher möchte ich beim Start ein Menü sehen, in dem ich mich registrieren, einloggen oder das Programm beenden kann, damit ich weiss, was ich machen kann.

**Akzeptanzkriterien**

- Das Startmenü zeigt die Optionen `1 Registrieren`, `2 Login` und `3 Beenden`.
- Ich wähle eine Option, indem ich die Nummer eingebe.
- Gegeben das Startmenü wird angezeigt, wenn ich `3` eingebe, dann erscheint `Auf Wiedersehen!` und das Programm wird beendet.
- Gegeben das Startmenü wird angezeigt, wenn ich `5` oder `abc` eingebe, dann erscheint `Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.` und das Menü wird nochmals angezeigt.

### US02: Registrieren

Als Besucher möchte ich mich mit Benutzername und Passwort registrieren, damit ich ein eigenes Spielerkonto habe.

**Akzeptanzkriterien**

- Der Benutzername muss mindestens 2 Zeichen lang sein, sonst erscheint `Benutzername zu kurz`.
- Der Benutzername darf nur einmal vorkommen. Gross- und Kleinschreibung spielt keine Rolle (`Ruben` und `ruben` gelten als gleicher Name).
- Gegeben ein Konto `Ruben` existiert, wenn ich mich als `ruben` registriere, dann erscheint `Benutzername bereits vorhanden`.
- Das Passwort muss mindestens 6 Zeichen lang sein. Gebe ich `abc12` (5 Zeichen) ein, erscheint `Passwort zu kurz` und ich muss es nochmals eingeben.
- Jedes neue Konto bekommt genau CHF 100 Startguthaben.
- Wenn alles stimmt, erscheint `Benutzer erstellt.` und nach Enter komme ich zurück ins Startmenü.
- Gebe ich beim Benutzernamen oder beim Passwort `1` ein, erscheint `Registrierung abgebrochen` und ich komme zurück ins Startmenü.

### US03: Login

Als Spieler möchte ich mich mit Benutzername und Passwort einloggen, damit ich auf mein Konto und mein Guthaben zugreifen kann.

**Akzeptanzkriterien**

- Mit richtigen Daten komme ich ins Hauptmenü und sehe meinen Namen und mein Guthaben.
- Beim Benutzernamen ist Gross-/Kleinschreibung egal, beim Passwort nicht.
- Gibt es den Namen nicht, erscheint `Login fehlgeschlagen, Benutzer nicht vorhanden.` Ist das Passwort falsch, erscheint `Passwort falsch.`
- Nach einer Fehlermeldung kann ich es nochmals versuchen oder mit 1 abbrechen.
- Gegeben ich habe beim letzten Mal mit CHF 40 aufgehört, wenn ich mich wieder einlogge, dann habe ich CHF 40 und nicht wieder CHF 100.

### US04: Hauptmenü

Als eingeloggter Spieler möchte ich ein Hauptmenü sehen, damit ich weiss, was ich machen kann.

**Akzeptanzkriterien**

- Das Hauptmenü wird nach dem Login angezeigt.
- Oben steht mein Name und aktuelles Guthaben, z. B. `Guthaben: CHF 100`.
- Es gibt die Optionen `1 Roulette`, `2 Statistik` und `3 Ausloggen`.
- Bei `3` werde ich ausgeloggt, komme zurück ins Startmenü und sehe `Sie wurden ausgeloggt.`
- Bei einer falschen Eingabe (z. B. `7` oder `abc`) erscheint `Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.` und das Menü wird nochmals angezeigt.
- Nach einer Runde Roulette oder nach der Statistik komme ich wieder ins Hauptmenü.

### US05: Mehrere Wetten pro Runde

Als Spieler möchte ich in einer Runde mehrere Wetten setzen können, damit ich mehrere Chancen auf einen Gewinn habe.

**Akzeptanzkriterien**

- Ich kann in einer Runde so viele Wetten setzen, wie ich will, z. B. CHF 10 auf die Zahl 6 und CHF 25 auf Rot.
- Nach jeder Wette sehe ich alle meine Wetten dieser Runde und wie viel Guthaben ich noch zur Verfügung habe.
- Danach wähle ich: `mehr einsetzen (1)`, `drehen (2)` oder `abbrechen (3)`. Bei einer anderen Eingabe erscheint `Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.`
- Gegeben mein Restguthaben ist kleiner als CHF 5, wenn ich `1` wähle, dann erscheint `Dein Guthaben reicht für keine weitere Wette.`
- Wenn ich abbreche, erscheint `Wetten gelöscht.`, alle Wetten dieser Runde werden gelöscht und mein Guthaben bleibt gleich.
- Nach dem Drehen oder Abbrechen erscheint `Weiterspielen? (j/n)`. Mit `j` beginnt eine neue Runde, mit jeder anderen Eingabe komme ich zurück ins Hauptmenü.

### US06: Einsatz eingeben

Als Spieler möchte ich, dass mein Einsatz geprüft wird, damit ich nicht mehr setzen kann, als ich habe.

**Akzeptanzkriterien**

- Der Einsatz muss eine ganze Zahl sein (z. B. `10`, nicht `7.5`)
- Der Mindesteinsatz ist CHF 5 pro Wette.
- Alle Einsätze einer Runde zusammen dürfen nicht höher als mein Guthaben sein.
- Bei der Eingabe steht, wie viel ich setzen darf. Gegeben ich habe CHF 100 und schon CHF 35 gesetzt, dann steht `Einsatz (CHF 5 bis 65):`. Setze ich CHF 70, erscheint `Ungültiger Einsatz.` CHF 65 wäre noch erlaubt.
- Bei `4`, `0`, `-10`, `7.5` oder `abc` erscheint `Ungültiger Einsatz.` und ich muss den Einsatz nochmals eingeben.

### US07: Wette wählen

Als Spieler möchte ich auf eine einzelne Zahl, auf Rot oder Schwarz oder auf Gerade oder Ungerade setzen, damit ich zwischen einem hohen Gewinn und einer besseren Gewinnchance wählen kann.

**Akzeptanzkriterien**

- Ich wähle die Wette in einem Menü: `1 Zahl`, `2 Rot`, `3 Schwarz`, `4 Gerade`, `5 Ungerade`.
- Bei `6` oder `abc` erscheint `Ungültige Eingabe, bitte 1-5 eingeben.` und ich muss nochmals wählen.
- Bei `1 Zahl` gebe ich eine Zahl von 0 bis 36 ein. Bei `abc` erscheint `Bitte eine Zahl eingeben.`, bei `37` oder `-1` erscheint `Die Zahl muss zwischen 0 und 36 liegen.` und ich muss die Zahl nochmals eingeben.
- Fällt meine Zahl, bekomme ich das 35-Fache meines Einsatzes plus meinen Einsatz zurück.
- Gegeben ich setze CHF 10 auf die Zahl 17, wenn die 17 fällt, dann bekomme ich CHF 360 zurück.
- Gewinnt eine Wette auf Rot, Schwarz, Gerade oder Ungerade, bekomme ich den doppelten Einsatz zurück (CHF 10 Einsatz ergibt CHF 20).
- Gegeben ich setze auf Rot, Schwarz, Gerade oder Ungerade, wenn die 0 fällt, dann verliere ich den Einsatz.

### US08: Letzte Gewinnzahlen anzeigen

Als Spieler möchte ich vor dem Setzen die letzten fünf Gewinnzahlen sehen, damit ich wie an der Anzeigetafel im Casino weiss, welche Zahlen zuletzt gefallen sind.

**Akzeptanzkriterien**

- Im Roulette-Bildschirm steht vor der ersten Wette `Letzte Zahlen:` mit bis zu fünf Zahlen, die neueste zuerst.
- Jede Zahl wird in ihrer Roulette-Farbe angezeigt (rot, schwarz oder grün).
- Die Zahlen werden als Liste in der Datei `letzte_zahlen.json` gespeichert, z. B. `[34, 10, 26, 25, 14]`.
- Gegeben die Datei enthält `[34, 10, 26, 25, 14]`, wenn die 7 fällt, dann enthält sie danach `[7, 34, 10, 26, 25]`.
- Die Liste gilt für alle Spieler gemeinsam. Abgebrochene Runden ändern sie nicht.
- Gegeben `letzte_zahlen.json` existiert nicht, wenn ich Roulette öffne, dann werden keine Zahlen angezeigt, das Programm stürzt nicht ab und die Datei wird bei der nächsten Drehung neu erstellt.

### US09: Roulette drehen und Ergebnis sehen

Als Spieler möchte ich das Roulette drehen und sehen, welche Zahl gefallen ist, damit ich weiss, ob ich gewonnen oder verloren habe.

**Akzeptanzkriterien**

- Die Zahl ist zufällig zwischen 0 und 36.
- Vor dem Ergebnis rollt die Kugel kurz über zufällige Zahlen und wird dabei langsamer.
- Die Zahl wird mit ihrer Farbe angezeigt, z. B. `14 (Rot)` oder `0 (Grün)`.
- Für jede Wette steht, ob sie gewonnen oder verloren hat.
- Danach wird das neue Guthaben angezeigt und gespeichert.

| Gegeben diese Wetten (Guthaben CHF 100) | Gefallene Zahl | Ergebnis pro Wette | Neues Guthaben |
|---|---|---|---|
| CHF 10 auf 6, CHF 25 auf Rot, CHF 35 auf 14 (zusammen CHF 70) | 14 (Rot) | 6 verliert, Rot +50, 14 +1260 | CHF 1340 |
| CHF 10 auf 6, CHF 25 auf Rot, CHF 35 auf 14 (zusammen CHF 70) | 0 (Grün) | alle verlieren | CHF 30 |
| CHF 20 auf Gerade | 7 (Rot) | Gerade verliert | CHF 80 |

### US10: Statistik anzeigen

Als Spieler möchte ich meine Statistik sehen, damit ich weiss, wie oft ich gewonnen und verloren habe.

**Akzeptanzkriterien**

- Angezeigt werden mein Name, mein Guthaben, die Anzahl Spiele, Gewinne und Verluste.
- Eine Drehung zählt als ein Spiel, auch wenn ich mehrere Wetten gesetzt habe. Abgebrochene Runden zählen nicht.
- Ein Spiel zählt als Gewinn, wenn ich mehr zurückbekomme, als ich gesetzt habe. Sonst ist es ein Verlust.
- Gegeben ich setze CHF 10 auf Rot und CHF 10 auf Schwarz, wenn eine rote Zahl fällt, dann bekomme ich CHF 20 zurück und das Spiel zählt als Verlust.
- Bei einem neuen Konto steht alles auf 0.

### US11: Game Over

Als Spieler möchte ich eine «Game Over»-Meldung bekommen, wenn mein Guthaben nicht mehr reicht, damit ich weiss, dass ich nicht mehr spielen kann.

**Akzeptanzkriterien**

- Gegeben mein Guthaben ist nach einer Drehung kleiner als CHF 5 (Mindesteinsatz), dann erscheint die Meldung `Game Over - dein Guthaben reicht nicht mehr zum Spielen.`
- Gegeben mein Guthaben ist kleiner als CHF 5, wenn ich im Hauptmenü Roulette wähle, dann erscheint `Game Over - Guthaben ist zu klein.` und ich komme nach Enter zurück ins Hauptmenü.
- Mit genau CHF 5 kann ich noch spielen.
- Statistik anzeigen und Ausloggen funktionieren weiterhin.
- Ich bekomme kein neues Startguthaben.

### US12: Spielerdaten speichern

Als Spieler möchte ich, dass meine Daten in einer Datei gespeichert werden, damit sie nach dem Beenden des Programms nicht verloren gehen.

**Akzeptanzkriterien**

- Alle Spieler stehen in `spieler.txt` eine Zeile pro Spieler im Format `Benutzername;Passwort;Guthaben;Spiele;Gewinne;Verluste`, z. B. `Ruben;geheim1;100;0;0;0`.
- Nach der Registrierung und nach jeder Drehung wird die Datei gespeichert.
- Gegeben `spieler.txt` existiert nicht, wenn das Programm startet, dann stürzt es nicht ab. Die Datei wird bei der ersten Registrierung neu erstellt.
- Kommt ein Benutzername mehrmals vor (z. B. `Ruben` und `ruben`), zählt die erste Zeile.
- Gegeben `spieler.txt` enthält die Zeile `Gian;pw1234;abc;0;0;0`, wenn die Datei geladen wird, dann wird diese Zeile übersprungen und alle anderen Spieler werden trotzdem geladen.

### US13: Farbige und übersichtliche Darstellung

Als Spieler möchte ich eine farbige und übersichtliche Anzeige, damit ich Meldungen, Roulette-Zahlen und mein Guthaben auf einen Blick erkenne und im Terminal den Überblick behalte.

**Akzeptanzkriterien**

- Vor jedem Menü und vor jedem Ergebnis wird der Bildschirm geleert.
- Jeder Bildschirm beginnt mit einem gelben, fetten Titel zwischen zwei Linien, z. B. `HAUPTMENÜ`.
- Fehlermeldungen sind rot (z. B. `Passwort zu kurz`), Erfolgsmeldungen grün (z. B. `Benutzer erstellt.`).
- Das Guthaben ist ab CHF 100 grün und darunter rot (CHF 100 grün, CHF 95 rot).
- Roulette-Zahlen erscheinen wie auf dem Tisch: weisse Schrift auf rotem, schwarzem oder grünem Feld. Beim Ergebnis sind gewonnene Wetten grün und verlorene rot.
- Die Farben funktionieren auch im Windows-Terminal.
- Nach der Registrierung, nach der Statistik und nach Game Over erscheint `Drücke Enter, um weiterzufahren` und das Programm wartet, bis ich Enter drücke.

### Use Cases

- Registrieren und Einloggen
- Wetten setzen (Zahl, Farbe, Gerade/Ungerade)
- Roulette drehen und Ergebnis anzeigen
- Letzte Gewinnzahlen anzeigen (`letzte_zahlen.json`)
- Statistik anzeigen
- Spielerdaten speichern und laden (`spieler.txt`)

---

## ✅ Projektanforderungen

Jede App muss die folgenden drei Kriterien erfüllen (siehe Projektrichtlinien auf Moodle):

1. Interaktive App (Konsoleneingabe)
2. Datenvalidierung (Eingaben prüfen)
3. Dateiverarbeitung (lesen/schreiben)

### 1. Interaktive App (Konsoleneingabe)

Das Programm läuft komplett in der Konsole. Die Benutzer können:

- sich registrieren, einloggen und ausloggen
- mehrere Wetten pro Runde setzen
- das Roulette drehen und das Ergebnis mit Farbe sehen
- die letzten fünf Gewinnzahlen sehen
- nach jeder Runde weiterspielen (j/n)
- ihre Statistik anzeigen
- das Programm über das Startmenü beenden

### 2. Datenvalidierung

Alle Eingaben werden geprüft, damit das Programm nicht abstürzt und keine falschen Werte gespeichert werden.

**Menüauswahl** (`menu.py`): Nur Zahlen werden angenommen. Text wie `abc` fängt `try/except` ab, andere Zahlen landen im `else` mit derselben Meldung.

```python
try:
    auswahl = int(input("Auswahl (1, 2, 3): "))
except ValueError:
    meldung = anzeige.farbig("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.", anzeige.ROT)
    continue
```

**Benutzername** (`konto.py`): Mindestens 2 Zeichen und nicht doppelt.

```python
elif len(benutzername) < 2:
    anzeige.fehler("Benutzername zu kurz")
elif benutzername.lower() in spieler:
    anzeige.fehler("Benutzername bereits vorhanden")
```

**Passwortlänge** (`konto.py`): Das Passwort muss mindestens 6 Zeichen haben.

```python
elif len(passwort) < 6:
    anzeige.fehler("Passwort zu kurz")
```

**Wettauswahl** (`roulette.py`): Nur die Auswahl 1 bis 5 ist erlaubt.

```python
try:
    auswahl = int(input("Auswahl (1-5)"))
except ValueError:
    anzeige.fehler("Ungültige Eingabe, bitte 1-5 eingeben.")
    continue
```

**Einsatz** (`roulette.py`): Ganze Zahl, mindestens CHF 5, höchstens das Restguthaben.

```python
def ist_gueltiger_einsatz(eingabe, restguthaben):
    try:
        einsatz = int(eingabe)
    except ValueError:
        return False
    else:
        return MINDESTEINSATZ <= einsatz <= restguthaben
```

**Zahl** (`roulette.py`): Nur Zahlen von 0 bis 36.

```python
try:
    zahl = int(input("Auf welche Zahl setzt du? (0-36)"))
except ValueError:
    anzeige.fehler("Bitte eine Zahl eingeben.")
    continue
if 0 <= zahl <= 36:
    return zahl
anzeige.fehler("Die Zahl muss zwischen 0 und 36 liegen.")
```

**Datei** (`daten.py`): Fehlerhafte Zeilen in `spieler.txt` werden übersprungen.

```python
try:
    guthaben = int(teile[2])
except ValueError:
    return None
```

### 3. Dateiverarbeitung

Das Programm liest und schreibt zwei Dateien im Ordner `hilfsdateien/` (beides in `daten.py`).

**`spieler.txt`** (Spielerdaten)

- **Lesen:** beim Registrieren, beim Login, im Hauptmenü und vor jeder Runde werden alle Spieler geladen. Fehlt die Datei, fängt `try/except FileNotFoundError` das ab und es gibt einfach noch keine Spieler.
- **Schreiben:** nach jeder Registrierung und nach jeder Drehung wird die Datei gespeichert. Bei der ersten Registrierung wird sie neu erstellt.

Beispiel `spieler.txt`:

```
Ruben;geheim1;100;0;0;0
Jonas;passwort;40;12;3;9
Noah;roulette99;1340;5;2;3
```

**`letzte_zahlen.json`** (letzte Gewinnzahlen)

- **Lesen:** vor jeder Runde mit `json.load`. Fehlt die Datei, bleibt die Liste leer.
- **Schreiben:** nach jeder Drehung mit `json.dump`. Die Datei enthält höchstens 5 Zahlen, die neueste zuerst.

Beispiel `letzte_zahlen.json`:

```
[14, 12, 12, 9, 28]
```

---

## ⚙️ Implementierung

### Technologie

- Python 3.x
- Umgebung: GitHub Codespaces
- Keine externen Bibliotheken

### 📂 Repository-Struktur

```
Programmierprojekt-Onlinecasino/
├── main.py                  # Startet das Programm
├── README.md                # Projektbeschreibung
└── hilfsdateien/
    ├── menu.py              # Startmenü und Hauptmenü
    ├── konto.py             # Registrieren, Login und Statistik
    ├── roulette.py          # Wette und Einsatz einlesen, Runde spielen, Game Over
    ├── auswertung.py        # Drehen, Farbe bestimmen, Gewinne berechnen
    ├── anzeige.py           # Farben, Titel, Linien und Kugel-Animation
    ├── konstanten.py        # Wettnamen (rot, schwarz, grün, gerade, ungerade)
    ├── daten.py             # spieler.txt und letzte_zahlen.json lesen und speichern
    ├── spieler.txt          # Spielerdaten (wird bei der ersten Registrierung erstellt)
    └── letzte_zahlen.json   # letzte fünf Gewinnzahlen (wird bei der ersten Drehung erstellt)
```

### Programm starten

1. Repository in GitHub Codespaces öffnen
2. Terminal öffnen und in den Projektordner `Programmierprojekt-Onlinecasino/` wechseln (die Pfade `hilfsdateien/...` gelten von dort aus)
3. Ausführen:

```
python3 main.py
```

Unter Windows heisst der Befehl `python main.py`.

### Verwendete Bibliotheken

- **random:** zum Ziehen der Roulette-Zahl zwischen 0 und 36 (`random.randint(0, 36)`) und für die zufälligen Zahlen in der Kugel-Animation.
- **os:** zum Leeren des Bildschirms (`cls` unter Windows, `clear` auf Mac/Linux) und um unter Windows die Farben im Terminal einzuschalten.
- **time:** für die kurzen Pausen in der Kugel-Animation (`time.sleep`).
- **json:** zum Lesen und Speichern der letzten Gewinnzahlen in `letzte_zahlen.json`.

Alle vier Bibliotheken gehören zur Python-Standardbibliothek, es muss also nichts installiert werden.

---

## 👥 Team & Beiträge

| Name | Beitrag |
|---|---|
| Jonas Ruf | `main.py` (Programmstart), `menu.py` (Start- und Hauptmenü) und `daten.py` (`spieler.txt` und `letzte_zahlen.json` lesen und speichern) |
| Ruben Macartney | `konto.py` (Registrieren, Login und Statistik) |
| Gian von Dach | `roulette.py` (Wetten, Einsatzprüfung, Runde spielen, Game Over) |
| Noah Schenker | `auswertung.py` (Drehen, Farbe bestimmen, Gewinne berechnen) |
| NAME EINTRAGEN | `anzeige.py` (Farben, Titel, Kugel-Animation) und `konstanten.py` (Wettnamen) |

---

## 📝 Lizenz

Dieses Projekt wurde zu Lernzwecken im Modul Programmieren Grundlagen erstellt.
MIT License