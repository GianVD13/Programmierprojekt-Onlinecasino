
from hilfsdateien import konto      # für registrieren, login, statistik
from hilfsdateien import roulette   # für Runde
from hilfsdateien import daten      # für laden (Guthaben im Hauptmenü anzeigen)   
from hilfsdateien import anzeige    # für Farben, Titel und Bildschirm leeren


# --------------------------------------------------
# Startmenü (vor dem Login)
# --------------------------------------------------

def startmenü():
    """Zeigt das Startmenü vor dem Login
    Das Menü kommt immer wieder, bis der Spieler 3 (Beenden) wählt.
    - 1: Registrieren (konto.registrieren())
    - 2: Login (konto.login()). Klappt der Log in, öffnet sich das Hauptmenü für diesen Spieler.
    - 3: Programm beenden
    Parameter: -
    Rückgabe: -"""
    meldung = "" # Text, der unter dem Menü angezeigt wird (z.B. ein Fehler)
    # while-Schleife: das Menü kommt immer wieder, bis man beendet
    while True:
        anzeige.bildschirm_leeren()
        anzeige.titel("ONLINE CASINO")

        print("1  Registrieren")
        print("2  Login")
        print("3  Beenden")
        anzeige.linie()

        if meldung != "": # gibt es eine Meldung vom letzten Durchgang?
            print(meldung)
            meldung = ""

        try:  # versuchen, die Eingabe in eine Zahl umzuwandeln
            auswahl = int(input("Auswahl (1, 2, 3): "))
        except ValueError:  # z.B. "abc" oder nur Enter
            meldung = anzeige.farbig("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.", anzeige.ROT)
            continue  # Menü nochmals anzeigen

        if auswahl == 1:  # ruft die Funktion registrieren in konto.py auf
            anzeige.bildschirm_leeren()
            konto.registrieren()
            anzeige.weiter() #Meldung von registrieren lesen lassen

        elif auswahl == 2:  # ruft die Funktion login in konto.py auf
            anzeige.bildschirm_leeren()
            name = konto.login()
            if name is not None:  # nur wenn der Login geklappt hat (bsp. man drückt 1 also abbrechen, login gibt none zurück)
                hauptmenü(name)  # Hauptmenü für diesen Spieler öffnen
                meldung = anzeige.farbig("Sie wurden ausgeloggt.", anzeige.GRUEN)  # wird im Startmenü angezeigt
            
        elif auswahl == 3:  # Programm beenden
            anzeige.erfolg("Auf Wiedersehen!")
            break

        else:
            meldung = anzeige.farbig("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.", anzeige.ROT)

# --------------------------------------------------
# Hauptmenü (nach dem Login)
# --------------------------------------------------

def hauptmenü(name):
    """Zeigt das Hauptmenü des eingeloggten Spielers an.
    Oben stehen Name und Guthaben. Das Menü kommt immer wieder,bis der Spieler 3 (Ausloggen) wählt.
    - 1: Roulette spielen (roulette.runde()). Nach jeder Runde kommt die Frage "Weiterspielen?". Bei Game Over geht es zurück ins Hauptmenü.
    - 2: Statistik anzeigen (konto.statistik())
    - 3: Ausloggen, zurück ins Startmenü
    Parameter:
        name (str): Benutzername von login
    Rückgabe: -"""
    meldung = "" # Text, der unter dem Menü angezeigt wird
    
    # while-Schleife: das Menü kommt immer wieder, bis man sich ausloggt
    while True:
        spieler = daten.laden()
        eintrag = spieler[name]

        anzeige.bildschirm_leeren()
        anzeige.titel("HAUPTMENÜ")
        print(f"Spieler: {eintrag['name']}")
        print(f"Guthaben: {anzeige.guthaben_farbig(eintrag['guthaben'])}")  # grün ab 100, sonst rot
        anzeige.linie()
        print("1  Roulette")
        print("2  Statistik")
        print("3  Ausloggen")
        anzeige.linie()

        if meldung != "":  # gibt es eine Meldung vom letzten Durchgang?
            print(meldung)
            meldung = ""


        try:  # versuchen, die Eingabe in eine Zahl umzuwandeln
            auswahl = int(input("Auswahl (1, 2, 3): "))
        except ValueError:  # z.B. "abc" oder nur Enter
            meldung = anzeige.farbig("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.", anzeige.ROT)
            continue  # Menü nochmals anzeigen

        if auswahl == 1:  # ruft die Funktion runde in roulette.py auf
            while True:  # Endlosschleife, endet nur mit break
                anzeige.bildschirm_leeren()
                guthaben = roulette.runde(name)
                
                if guthaben < roulette.MINDESTEINSATZ:  # Game Over (US11)
                    anzeige.weiter()
                    break  # zurück ins Hauptmenü
                
                wahl = input("Weiterspielen? (j/n): ").strip().lower()
                if wahl != "j":  # alles ausser j heisst: zurück
                    break  # Schleife verlassen, zurück ins Hauptmenü

        elif auswahl == 2:  # ruft die Funktion statistik in konto.py auf
            anzeige.bildschirm_leeren()
            konto.statistik(name)
            anzeige.weiter()

        elif auswahl == 3:  # zurück zum Startmenü (die Meldung "ausgeloggt" zeigt das Startmenü an)
            break

        else:
            meldung = anzeige.farbig("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.", anzeige.ROT)


