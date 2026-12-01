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
# Eine Runde spielen
# --------------------------------------------------

def runde(name):
    spieler = daten.laden()
    eintrag = spieler[name]
    guthaben = eintrag["guthaben"]

    anzeige.titel("ROULETTE")
    print(f"Guthaben: {anzeige.guthaben_farbig(guthaben)}")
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

        print("1  Mehr einsetzen")
        print("2  Drehen")
        print("3  Abbrechen")

        try:  # versuchen, die Eingabe in eine Zahl umzuwandeln
            wahl = int(input("Auswahl (1, 2, 3): "))
        except ValueError:  # z.B. "abc" oder nur Enter
            anzeige.fehler("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.")
            continue  # Menü nochmals anzeigen

        if wahl == 1:
            if restguthaben < MINDESTEINSATZ:
                anzeige.fehler("Dein Guthaben reicht für keine weitere Wette.")
            else:
                neue_wette = True

        elif wahl == 2:
            if len(wetten) == 0:
                anzeige.fehler("Keine Wette gesetzt.")
            else:
                zahl = auswertung.drehen()
                auswertung.auswerten(spieler, name, wetten, zahl)
                daten.speichern(spieler)

                if eintrag["guthaben"] < MINDESTEINSATZ:
                    anzeige.fehler("Game Over - dein Guthaben reicht nicht mehr zum Spielen.")
                runde_laeuft = False

        elif wahl == 3:
            print("Wetten gelöscht.")
            runde_laeuft = False

        else:
            anzeige.fehler("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.")
    
    return eintrag["guthaben"]  # NEU: aktuelles Guthaben an das Menü zurückgeben