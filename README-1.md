# 🎰 Online Casino – Roulette (Konsole)

Projektarbeit im Modul **Programmieren Grundlagen**, FHNW, BSc BIT.

**Team:** Jonas Ruf, Ruben Macartney, Gian von Dach, Noah Schenker

---

## 📝 Analyse

### Problem

Wer Roulette spielen möchte, braucht ein Casino oder eine Online-Plattform mit echtem Geld. Das Spiel ist so nicht ohne Risiko ausprobierbar. Wer von Hand spielt, verrechnet sich ausserdem leicht bei den Gewinnen, und der Kontostand und die Statistik über mehrere Spielabende gehen verloren.

### Szenario

Das Online Casino löst diesen Teil des Problems: Eine Person startet das Programm, erstellt ein Konto mit Spielgeld (CHF 100 Startguthaben) und spielt Roulette in der Konsole. Das Programm prüft alle Einsätze, berechnet die Gewinne automatisch und speichert Guthaben und Statistik in einer Datei, damit beim nächsten Login alles wieder da ist. Wie auf der Anzeigetafel im Casino sieht man vor jeder Runde die letzten fünf Gewinnzahlen. Farben machen Meldungen, Roulette-Zahlen und das Guthaben auf einen Blick erkennbar.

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

- Das Startmenü zeigt die Optionen **1** Registrieren, **2** Login und **3** Beenden.
- Ich wähle eine Option, indem ich die Nummer eingebe.
- Gegeben das Startmenü wird angezeigt, wenn ich `3` eingebe, dann erscheint `Auf Wiedersehen!` und das Programm wird beendet.
- Gegeben das Startmenü wird angezeigt, wenn ich `5` oder `abc` eingebe, dann erscheint `Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.` und das Menü wird nochmals angezeigt.

### US02: Registrieren

Als Besucher möchte ich mich mit Benutzername und Passwort registrieren, damit ich ein eigenes Spielerkonto habe.

**Akzeptanzkriterien**

- Der Benutzername muss mindestens 2 Zeichen lang sein, sonst erscheint `Benutzername zu kurz`.
- Jeder Benutzername darf nur einmal vorkommen, Gross-/Kleinschreibung spielt keine Rolle. Gegeben ein Konto `Ruben` existiert, wenn ich mich als `ruben` registriere, dann erscheint `Benutzername bereits vorhanden`.
- Das Passwort muss mindestens 6 Zeichen lang sein. Bei `abc12` (5 Zeichen) erscheint `Passwort zu kurz`.
- Nach einer Fehlermeldung kann ich die Eingabe wiederholen. Mit `1` breche ich die Registrierung ab.
- Jedes neue Konto bekommt CHF 100 Startguthaben. Es erscheint `Benutzer erstellt.` und nach Enter bin ich wieder im Startmenü.

### US03: Login

Als Spieler möchte ich mich mit Benutzername und Passwort einloggen, damit ich auf mein Konto und mein Guthaben zugreifen kann.

**Akzeptanzkriterien**

- Beim Benutzernamen spielt Gross-/Kleinschreibung keine Rolle, beim Passwort schon.
- Gibt es den Namen nicht, erscheint `Login fehlgeschlagen, Benutzer nicht vorhanden.` Ist das Passwort falsch, erscheint `Passwort falsch.`
- Nach einer Fehlermeldung kann ich es nochmals versuchen oder mit `1` abbrechen.
- Mit richtigen Daten komme ich ins Hauptmenü.
- Gegeben ich habe beim letzten Mal mit CHF 40 aufgehört, wenn ich mich wieder einlogge, dann habe ich CHF 40 und nicht wieder CHF 100.

### US04: Hauptmenü

Als eingeloggter Spieler möchte ich ein Hauptmenü sehen, damit ich weiss, was ich machen kann.

**Akzeptanzkriterien**

- Oben stehen mein Name und mein aktuelles Guthaben, z. B. `Guthaben: CHF 100`.
- Es gibt die Optionen **1** Roulette, **2** Statistik und **3** Ausloggen.
- Bei `7` oder `abc` erscheint `Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.` und das Menü wird nochmals angezeigt.
- Bei `3` werde ich ausgeloggt und sehe im Startmenü `Sie wurden ausgeloggt.`
- Nach der Statistik oder nach dem Roulette komme ich wieder ins Hauptmenü.

### US05: Mehrere Wetten pro Runde

Als Spieler möchte ich in einer Runde mehrere Wetten setzen können, damit ich mehrere Chancen auf einen Gewinn habe.

**Akzeptanzkriterien**

- Nach jeder Wette sehe ich alle Wetten dieser Runde und mein Restguthaben.
- Danach wähle ich: `1` weitere Wette, `2` drehen oder `3` abbrechen.
- Reicht das Restguthaben nicht mehr für CHF 5, erscheint bei `1` die Meldung `Dein Guthaben reicht für keine weitere Wette.`
- Bei `3` erscheint `Wetten gelöscht.` und mein Guthaben bleibt gleich.
- Nach der Runde werde ich gefragt `Weiterspielen? (j/n)`. Mit `j` beginnt eine neue Runde, sonst komme ich ins Hauptmenü.

### US06: Einsatz eingeben

Als Spieler möchte ich, dass mein Einsatz geprüft wird, damit ich nicht mehr setzen kann, als ich habe.

**Akzeptanzkriterien**

- Der Einsatz muss eine ganze Zahl sein, mindestens CHF 5 und höchstens mein noch verfügbares Guthaben.
- Die Eingabe zeigt den erlaubten Bereich an, z. B. `Einsatz (CHF 5 bis 65):`.
- Bei `4`, `0`, `-10`, `7.5` oder `abc` erscheint `Ungültiger Einsatz.` und ich muss den Einsatz nochmals eingeben.
- Gegeben ich habe CHF 100 und schon CHF 35 gesetzt, wenn ich CHF 70 eingebe, dann erscheint `Ungültiger Einsatz.` CHF 65 ist noch erlaubt.

### US07: Wette wählen

Als Spieler möchte ich auf eine Zahl, eine Farbe oder Gerade/Ungerade setzen, damit ich zwischen einem hohen Gewinn und einer höheren Gewinnchance wählen kann.

**Akzeptanzkriterien**

- Erlaubt sind die Zahlen 0 bis 36 sowie `rot`, `schwarz`, `gerade` und `ungerade`.
- Gross-/Kleinschreibung und Leerzeichen am Rand spielen keine Rolle (`ROT` gilt als `rot`).
- Bei `37`, `-1`, `grün` oder `abc` erscheint `Ungültige Wette.` und ich muss die Wette nochmals eingeben.
- Gegeben ich setze CHF 10 auf die Zahl 17, wenn die 17 fällt, dann bekomme ich CHF 360 zurück (35-facher Gewinn plus Einsatz).
- Gegeben ich setze CHF 10 auf Rot, wenn eine rote Zahl fällt, dann bekomme ich CHF 20 zurück.
- Gegeben ich setze auf Rot, Schwarz, Gerade oder Ungerade, wenn die 0 fällt, dann verliere ich den Einsatz.

### US08: Letzte Gewinnzahlen anzeigen

Als Spieler möchte ich vor dem Setzen die letzten fünf Gewinnzahlen sehen, damit ich wie an der Anzeigetafel im Casino weiss, welche Zahlen zuletzt gefallen sind.

**Akzeptanzkriterien**

- Im Roulette-Bildschirm steht vor der ersten Wette `Letzte Zahlen:` mit bis zu fünf Zahlen, die neueste zuerst.
- Jede Zahl wird in ihrer Roulette-Farbe angezeigt (rot, schwarz oder grün).
- Die Zahlen werden als Liste in der Datei `letzte_zahlen.json` gespeichert, z. B. `[34, 10, 26, 25, 14]`.
- Gegeben die Datei enthält `[34, 10, 26, 25, 14]`, wenn die 7 fällt, dann enthält sie danach `[7, 34, 10, 26, 25]`.
- Die Liste gilt für alle Spieler gemeinsam. Abgebrochene Runden ändern sie nicht.
- Gegeben `letzte_zahlen.json` existiert nicht, wenn ich Roulette öffne, dann erscheint `Error: 'letzte_zahlen.json' nicht gefunden`, das Programm stürzt nicht ab und die Datei wird bei der nächsten Drehung neu erstellt.

### US09: Roulette drehen und Ergebnis sehen

Als Spieler möchte ich das Roulette drehen und sehen, welche Zahl gefallen ist, damit ich weiss, ob ich gewonnen oder verloren habe.

**Akzeptanzkriterien**

- Die Zahl ist zufällig zwischen 0 und 36.
- Vor dem Ergebnis rollt die Kugel kurz über zufällige Zahlen und wird dabei langsamer.
- Die Zahl wird mit ihrer Farbe angezeigt, z. B. `Die Kugel fällt auf: 14 (Rot)` oder `0 (Grün)`.
- Für jede Wette steht, ob sie gewonnen oder verloren hat, z. B. `CHF 25 auf rot: gewonnen, du bekommst CHF 50`.
- Danach wird das neue Guthaben angezeigt und gespeichert.

| Gegeben diese Wetten (Guthaben CHF 100) | Gefallene Zahl | Ergebnis pro Wette | Neues Guthaben |
|---|---|---|---|
| CHF 10 auf 6, CHF 25 auf Rot, CHF 35 auf 14 (zusammen CHF 70) | 14 (Rot) | 6 verliert, Rot bringt CHF 50, 14 bringt CHF 1260 | CHF 1340 |
| CHF 10 auf 6, CHF 25 auf Rot, CHF 35 auf 14 (zusammen CHF 70) | 0 (Grün) | alle verlieren | CHF 30 |
| CHF 20 auf Gerade | 7 (Rot) | Gerade verliert | CHF 80 |

### US10: Statistik anzeigen

Als Spieler möchte ich meine Statistik sehen, damit ich weiss, wie oft ich gewonnen und verloren habe.

**Akzeptanzkriterien**

- Angezeigt werden Name, Guthaben, Anzahl Spiele, Gewinne und Verluste.
- Eine Drehung zählt als ein Spiel, egal wie viele Wetten ich gesetzt habe. Abgebrochene Runden zählen nicht.
- Ein Spiel zählt als Gewinn, wenn ich mehr zurückbekomme, als ich gesetzt habe, sonst als Verlust.
- Gegeben ich setze CHF 10 auf Rot und CHF 10 auf Schwarz, wenn eine rote Zahl fällt, dann bekomme ich CHF 20 zurück und das Spiel zählt als Verlust.
- Bei einem neuen Konto steht alles auf 0.

### US11: Game Over

Als Spieler möchte ich eine «Game Over»-Meldung bekommen, wenn mein Guthaben nicht mehr reicht, damit ich weiss, dass ich nicht mehr spielen kann.

**Akzeptanzkriterien**

- Gegeben mein Guthaben ist nach einer Drehung kleiner als CHF 5, dann erscheint `Game Over - dein Guthaben reicht nicht mehr zum Spielen.`
- Gegeben mein Guthaben ist kleiner als CHF 5, wenn ich im Hauptmenü Roulette wähle, dann erscheint `Game Over - Guthaben ist zu klein.` und ich kann nicht wetten.
- Mit genau CHF 5 kann ich noch spielen.
- Statistik und Ausloggen funktionieren weiterhin. Ich bekomme kein neues Startguthaben.

### US12: Spielerdaten speichern

Als Spieler möchte ich, dass meine Daten in einer Datei gespeichert werden, damit sie nach dem Beenden des Programms nicht verloren gehen.

**Akzeptanzkriterien**

- Alle Spieler stehen in `spieler.txt`, eine Zeile pro Spieler im Format `Benutzername;Passwort;Guthaben;Spiele;Gewinne;Verluste`, z. B. `Ruben;geheim1;100;0;0;0`.
- Die Datei wird nach jeder Registrierung und nach jeder Drehung gespeichert.
- Gegeben `spieler.txt` existiert nicht, wenn ich mich registriere oder einlogge, dann wird sie neu erstellt und das Programm stürzt nicht ab.
- Gegeben `spieler.txt` enthält die Zeile `Gian;pw1234;abc;0;0;0`, wenn die Datei geladen wird, dann wird diese Zeile übersprungen und alle anderen Spieler werden trotzdem geladen.
- Kommt ein Name zweimal vor, zählt die erste Zeile.

### US13: Farbige und übersichtliche Darstellung

Als Spieler möchte ich eine farbige und übersichtliche Anzeige, damit ich Meldungen, Roulette-Zahlen und mein Guthaben auf einen Blick erkenne und im Terminal den Überblick behalte.

**Akzeptanzkriterien**

- Vor jedem Menü und vor jedem Ergebnis wird der Bildschirm geleert.
- Jeder Bildschirm beginnt mit einem gelben, fetten Titel zwischen zwei Linien, z. B. `HAUPTMENÜ`.
- Fehlermeldungen sind rot (z. B. `Passwort zu kurz`), Erfolgsmeldungen grün (z. B. `Benutzer erstellt.`).
- Das Guthaben ist ab CHF 100 grün und darunter rot (CHF 100 grün, CHF 95 rot).
- Roulette-Zahlen erscheinen wie auf dem Tisch: weisse Schrift auf rotem, schwarzem oder grünem Feld. Beim Ergebnis sind gewonnene Wetten grün und verlorene rot.
- Nach der Statistik und nach Game Over erscheint `Drücke Enter, um weiterzufahren` und das Programm wartet, bis ich Enter drücke.
- Die Farben funktionieren auch im Windows-Terminal.

### Use Cases

- Registrieren und Einloggen
- Wetten setzen (Zahl, Farbe, Gerade/Ungerade)
- Roulette drehen und Ergebnis anzeigen
- Letzte fünf Gewinnzahlen anzeigen (`letzte_zahlen.json`)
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

- sich registrieren, einloggen und ausloggen (Registrierung und Login mit `1` abbrechen)
- die letzten fünf Gewinnzahlen sehen
- mehrere Wetten pro Runde setzen
- das Roulette drehen und das Ergebnis farbig sehen
- nach jeder Runde wählen, ob sie weiterspielen
- ihre Statistik anzeigen
- das Programm über das Startmenü beenden

### 2. Datenvalidierung

Alle Eingaben werden geprüft, damit das Programm nicht abstürzt und keine falschen Werte gespeichert werden.

**Menüauswahl** (`menu.py`): Eingaben, die keine Zahl sind, werden abgefangen. Zahlen ausser 1, 2 und 3 landen im `else`-Zweig mit derselben Meldung.

```python
try:
    auswahl = int(input("Auswahl (1, 2, 3): "))
except ValueError:  # z.B. "abc" oder nur Enter
    meldung = anzeige.farbig("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.", anzeige.ROT)
    continue
```

**Benutzername und Passwort** (`konto.py`): Mindestlänge und keine doppelten Namen.

```python
elif len(benutzername) < 2:
    anzeige.fehler("Benutzername zu kurz")
elif benutzername.lower() in spieler:
    anzeige.fehler("Benutzername bereits vorhanden")
```

```python
elif len(passwort) < 6:
    anzeige.fehler("Passwort zu kurz")
```

**Wette** (`roulette.py`): Nur die vier Wörter oder eine Zahl von 0 bis 36.

```python
def ist_gueltige_wette(eingabe):
    if eingabe in ERLAUBTE_WOERTER:
        return True
    try:
        zahl = int(eingabe)
    except ValueError:
        return False
    else:
        return 0 <= zahl <= 36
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

**Dateien** (`daten.py`): Fehlerhafte Zeilen in `spieler.txt` werden übersprungen, fehlende Dateien führen nicht zum Absturz.

```python
try:
    guthaben = int(teile[2])
    ...
except ValueError:  # z.B. int("abc") geht nicht
    return None     # Zeile ist fehlerhaft und wird übersprungen
```

### 3. Dateiverarbeitung

Das Programm arbeitet mit zwei Dateien im Ordner `hilfsdateien/`:

| Datei | Format | Inhalt | Wird gelesen | Wird geschrieben |
|---|---|---|---|---|
| `spieler.txt` | Text, eine Zeile pro Spieler | Name, Passwort, Guthaben, Statistik | bei Registrierung, Login, Hauptmenü, Roulette und Statistik | nach jeder Registrierung und jeder Drehung |
| `letzte_zahlen.json` | JSON-Liste | die letzten fünf Gewinnzahlen | zu Beginn jeder Roulette-Runde | nach jeder Drehung |

Fehlt `spieler.txt`, wird sie leer neu erstellt. Fehlt `letzte_zahlen.json`, erscheint eine Meldung und die Datei wird bei der nächsten Drehung neu erstellt.

**spieler.txt** – Beispiel:

```
Ruben;geheim1;100;0;0;0
Jonas;passwort;40;12;3;9
Noah;roulette99;1340;5;2;3
```

**letzte_zahlen.json** – Beispiel:

```json
[34, 10, 26, 25, 14]
```

JSON ist ein Textformat, das Python mit dem Modul `json` direkt in eine Liste umwandeln kann (`json.load`) und wieder in die Datei schreibt (`json.dump`). So muss die Liste nicht von Hand zerlegt werden wie bei `spieler.txt`.

```python
def zahl_speichern(zahl):
    zahlen = letzte_zahlen_laden()  # alte Liste holen
    zahlen.insert(0, zahl)          # neue Zahl vorne einfügen
    zahlen = zahlen[:5]             # nur die letzten 5 behalten
    with open(ZAHLEN_DATEI, "w", encoding="utf-8") as datei:
        json.dump(zahlen, datei)    # Liste in die Datei schreiben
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
├── main.py                 # Startet das Programm
├── README.md               # Projektbeschreibung
└── hilfsdateien/
    ├── menu.py             # Startmenü und Hauptmenü
    ├── konto.py            # Registrieren, Login und Statistik
    ├── roulette.py         # Wette und Einsatz einlesen, letzte Zahlen zeigen, Runde spielen, Game Over
    ├── auswertung.py       # Drehen, Farbe bestimmen, Gewinne berechnen
    ├── anzeige.py          # Farben, Titel, Linien, Bildschirm leeren, Kugel-Animation
    ├── daten.py            # spieler.txt und letzte_zahlen.json lesen und speichern
    ├── spieler.txt         # Spielerdaten (wird automatisch erstellt)
    └── letzte_zahlen.json  # Letzte fünf Gewinnzahlen
```

### Programm starten

1. Repository in GitHub Codespaces öffnen
2. Terminal im Hauptordner öffnen (wichtig, weil die Dateipfade mit `hilfsdateien/` beginnen)
3. Ausführen:

```
python3 main.py
```

### Farben im Terminal

Die Farben funktionieren mit ANSI-Farbcodes. Das sind spezielle Zeichenfolgen, die das Terminal als Befehl versteht, z. B. `\033[91m` für rote Schrift. `\033[0m` schaltet die Farbe wieder aus. Alle Farben sind in `anzeige.py` festgelegt, damit das ganze Casino gleich aussieht.

```python
def farbig(text, farbe):  # gibt den Text in der gewünschten Farbe zurück
    return f"{farbe}{text}{RESET}"

def guthaben_farbig(betrag):  # grün ab 100 CHF, sonst rot
    if betrag >= 100:
        return farbig(f"CHF {betrag}", GRUEN)
    return farbig(f"CHF {betrag}", ROT)
```

Unter Windows schaltet `os.system("")` beim Programmstart die Farbcodes im Terminal ein.

### Verwendete Bibliotheken

- **random:** zum Ziehen der Roulette-Zahl zwischen 0 und 36 (`random.randint(0, 36)`) und für die zufälligen Zahlen in der Kugel-Animation.
- **json:** zum Lesen und Schreiben von `letzte_zahlen.json`.
- **os:** zum Leeren des Bildschirms (`cls` unter Windows, `clear` unter Mac/Linux) und zum Einschalten der Farben unter Windows.
- **time:** für die kurzen Pausen in der Kugel-Animation.

Alle Bibliotheken gehören zur Python-Standardbibliothek, es muss also nichts installiert werden.

---

## 👥 Team & Beiträge

| Name | Beitrag |
|---|---|
| Jonas Ruf | `main.py` (Start- und Hauptmenü, Programmablauf) und `daten.py` (Spielerdaten lesen und speichern) |
| Ruben Macartney | `konto.py` (Registrieren und Login) |
| Gian von Dach | `roulette.py` (Wetten, Einsatzprüfung, Drehen, Gewinnberechnung) |
| Noah Schenker | `auswertung.py` (Statistik und Game Over) |

---

## 📝 Lizenz

Dieses Projekt wurde zu Lernzwecken im Modul Programmieren Grundlagen erstellt.
MIT License
