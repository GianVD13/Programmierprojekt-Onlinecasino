# ==================================================
# roulette.py
# Eine Runde Roulette: Wetten setzen, drehen oder abbrechen
# ==================================================

from hilfsdateien import auswertung
from hilfsdateien import daten
from hilfsdateien import anzeige  # für Titel, Linien und farbige Meldungen


# --------------------------------------------------
# Einstellungen
# --------------------------------------------------

MINDESTEINSATZ = 5
ERLAUBTE_WOERTER = ["rot", "schwarz", "gerade", "ungerade"]


# --------------------------------------------------
# Wette einlesen
# --------------------------------------------------

def ist_gueltige_wette(eingabe):  # prüft, ob die Eingabe eine erlaubte Wette ist
    if eingabe in ERLAUBTE_WOERTER:
        return True

    try:
        zahl = int(eingabe)
    except ValueError:
        return False
    else:
        return 0 <= zahl <= 36


# Einlesen im Loop: schaut, ob die Wette richtig eingegeben wird.
# Mit .strip() und .lower() werden Falscheingaben korrigiert.
def wette_einlesen():
    print()
    text = "Worauf setzt du? (0-36, rot, schwarz, gerade, ungerade): "
    eingabe = input(text).strip().lower()

    while not ist_gueltige_wette(eingabe):
        anzeige.fehler("Ungültige Wette.")
        eingabe = input(text).strip().lower()

    if eingabe in ERLAUBTE_WOERTER:
        return eingabe
    return int(eingabe)


# --------------------------------------------------
# Einsatz einlesen
# --------------------------------------------------

def ist_gueltiger_einsatz(eingabe, restguthaben):  # prüft, ob der Einsatz im erlaubten Bereich ist
    try:
        einsatz = int(eingabe)
    except ValueError:
        return False
    else:
        return MINDESTEINSATZ <= einsatz <= restguthaben


def einsatz_einlesen(restguthaben):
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
    zahlen = daten.letzte_zahlen_laden()
    text = "Letzte Zahlen: "
    for zahl in zahlen:
        text = text + anzeige.zahl_feld(zahl, auswertung.farbe(zahl))
    print(text)

# --------------------------------------------------
# Eine Runde spielen
# --------------------------------------------------

def runde(name):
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