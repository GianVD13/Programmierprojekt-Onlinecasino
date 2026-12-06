# ==================================================
# roulette.py
# Eine Runde Roulette: Wetten setzen, drehen oder abbrechen
# ==================================================

from hilfsdateien import auswertung
from hilfsdateien import daten
from hilfsdateien import anzeige  # für Titel, Linien und farbige Meldungen
from hilfsdateien import konstanten 


# --------------------------------------------------
# Einstellungen
# --------------------------------------------------

MINDESTEINSATZ = 5

# --------------------------------------------------
# Wette einlesen
# --------------------------------------------------

def zahl_einlesen():
    """"Fragt den Spieler, auf welche Zahl er setzt. Fragt so lange nach, bis eine Zahl zwischen 0 und 36 eingegeben wird
    Parameter: .
    Rückgabe: int (gewählte Zahl 0-26)"""

    while True:
        try:
            zahl = int(input("Auf welche Zahl setzt du? (0-36)"))
        except ValueError:
            anzeige.fehler("Bitte eine Zahl eingeben.")
            continue
        if 0 <= zahl <= 36:
            return zahl
        anzeige.fehler("Die Zahl muss zwischen 0 und 36 liegen.")

def wette_einlesen():
    """"Zeigt das Wettmenü und liest ein, worauf ein Spieler setzt.
    Fragt so lange nach, bis die Auswhahl 1-5 eingegeben wird
    Parameter: -
    Rückgabe: int (Zahl 0-36) oder
    str: (rot, schwarz, gerade oder ungerade aus konstante.py) """
    print()
    print("Worauf setzt du?")
    print("1 Zahl")
    print("2 Rot")
    print("3 Schwarz")
    print("4 Gerade")
    print("5 Ungerade")
    anzeige.linie()

    while True:
        try:
            auswahl =int(input("Auswahl (1-5)"))
        except ValueError:
            anzeige.fehler("Ungültige Eingabe, bitte 1-5 eingeben.")
            continue

        if auswahl == 1:
            return zahl_einlesen()
        elif auswahl == 2:
            return konstanten.FARBE_ROT
        elif auswahl == 3:
            return konstanten.FARBE_SCHWARZ
        elif auswahl == 4:
            return konstanten.WETTE_GERADE
        elif auswahl == 5:
            return konstanten.WETTE_UNGERADE
        else:
            anzeige.fehler("Ungültige Eingabe, bitte 1-5 eingeben.")

# --------------------------------------------------
# Einsatz einlesen
# --------------------------------------------------

def ist_gueltiger_einsatz(eingabe, restguthaben):  
    """Prüft ob eingegebener Einsatz erlaubt ist
    Erlaubt ist Mindesteinsatz bis Restguthaben
    Parameter:
        eingabe (str): Text welcher Spieler gewählt hat
        restguthaben (int): So viel Geld hat er noch
    Rückgabe:
        bool: True, wenn gültig, sonst False """
    try:
        einsatz = int(eingabe)
    except ValueError:
        return False
    else:
        return MINDESTEINSATZ <= einsatz <= restguthaben


def einsatz_einlesen(restguthaben):
    """Fragt den Einsatz hab, bis gültiger Betrag eingegeben
    Parameter:
        restguthaben (int): so viel Geld hat der Spieler noch
    Rückgabe:
        int: Einsatz """
    text = f"Einsatz (CHF {MINDESTEINSATZ} bis {restguthaben}): "
    eingabe = input(text)

    while not ist_gueltiger_einsatz(eingabe, restguthaben):
        anzeige.fehler("Ungültiger Einsatz.")
        eingabe = input(text)

    return int(eingabe)


# --------------------------------------------------
# Wetten anzeigen
# --------------------------------------------------

def wetten_anzeigen(wetten, restguthaben):
    """Zeigt alle Wetten dieser Runde und das Restguthaben an
    Parameter:
        wetten (list): Liste mit allen Wetten. Jede Wette ist eine Dictionary Bsp: {"auf": "rot", "gerade", "einsatz": 10}
        restguthaben (int): Guthaben für nächste Wette
    Rückgabe: Ausgabe Terminal """
    anzeige.linie()
    print("Deine Wetten:")

    for wette in wetten:
        print(f"  CHF {wette['einsatz']} auf {wette['auf']}")

    print(f"Restguthaben: CHF {restguthaben}")
    anzeige.linie()

# --------------------------------------------------
# Letzte 5 Zahlen anzeigen
# --------------------------------------------------

def letzte_zahlen_anzeigen():
    """Zeigt die letzten Gewinnzahlen farbig an. Zahlen aus JSON-File
    Parameter: -
    Rückgabe: Ausgabe Terminal """
    zahlen = daten.letzte_zahlen_laden()
    text = "Letzte Zahlen: "
    for zahl in zahlen:
        text = text + anzeige.zahl_feld(zahl, auswertung.farbe(zahl))
    print(text)

# --------------------------------------------------
# Eine Runde spielen
# --------------------------------------------------

def runde(name):
    """Roulette Runde
    Mehrer Wetten setzen, danach drehen oder abbrechen. Nach drehen Resultet auswerten und Guthaben speichern.
    Parameter:
    name (str): Benutzername des Spielers
    Rückgabe:
    int: Guthaben nächste Runde """
    spieler = daten.laden()
    eintrag = spieler[name]
    guthaben = eintrag["guthaben"]

    anzeige.titel("ROULETTE")
    print(f"Guthaben: {anzeige.guthaben_farbig(guthaben)}")
    letzte_zahlen_anzeigen()
    anzeige.linie()

    if guthaben < MINDESTEINSATZ:
        anzeige.fehler("Game Over - Guthaben ist zu klein.")
        return guthaben

    # Liste für alle Wetten dieser Runde
    wetten = []
    restguthaben = guthaben

    # Solange runde_laeuft True ist, läuft die Schleife weiter.
    # neue_wette = True heisst: als Nächstes wird eine neue Wette eingelesen.
    runde_laeuft = True
    neue_wette = True

    while runde_laeuft:

        # neue Wette einlesen und in die Liste legen
        if neue_wette:
            auf = wette_einlesen()
            einsatz = einsatz_einlesen(restguthaben)
            wetten.append({"auf": auf, "einsatz": einsatz})
            restguthaben = restguthaben - einsatz
            wetten_anzeigen(wetten, restguthaben)
            neue_wette = False

        wahl = input("mehr einsetzen (1) / drehen (2) / abbrechen? (3) ")

        if wahl == "1":
            if restguthaben < MINDESTEINSATZ:
                anzeige.fehler("Dein Guthaben reicht für keine weitere Wette.")
            else:
                neue_wette = True

        elif wahl == "2":
            if len(wetten) == 0:
                anzeige.fehler("Keine Wette gesetzt.")
            else:
                zahl = auswertung.drehen()
                daten.zahl_speichern(zahl)
                auswertung.auswerten(spieler, name, wetten, zahl)
                daten.speichern(spieler)
            

                if eintrag["guthaben"] < MINDESTEINSATZ:
                    anzeige.fehler("Game Over - dein Guthaben reicht nicht mehr zum Spielen.")
                runde_laeuft = False

        elif wahl == "3":
            print("Wetten gelöscht.")
            runde_laeuft = False

        else:
            anzeige.fehler("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.")
    
    return eintrag["guthaben"]  # aktuelles Guthaben an das Menü zurückgeben