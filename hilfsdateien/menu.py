
from hilfsdateien import konto      # für registrieren, login, statistik
from hilfsdateien import roulette   # für Runde
from hilfsdateien import daten      # für laden (Guthaben im Hauptmenü anzeigen)   


# --------------------------------------------------
# Startmenü (vor dem Login)
# --------------------------------------------------

def startmenü():
    # while-Schleife: das Menü kommt immer wieder, bis man beendet
    while True:
        print()
        print("=" * 40)
        print("ONLINE CASINO".center(40))
        print("-" * 40)
        print("1  Registrieren")
        print("2  Login")
        print("3  Beenden")
        print("=" * 40)

        try:  # versuchen, die Eingabe in eine Zahl umzuwandeln
            auswahl = int(input("Auswahl (1, 2, 3): "))
        except ValueError:  # z.B. "abc" oder nur Enter
            print("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.")
            continue  # Menü nochmals anzeigen

        if auswahl == 1:  # ruft die Funktion registrieren in konto.py auf
            konto.registrieren()

        elif auswahl == 2:  # ruft die Funktion login in konto.py auf
            name = konto.login()
            if name is not None:  # nur wenn der Login geklappt hat (bsp. man drückt 1 also abbrechen, login gibt none zurück)
                hauptmenü(name)  # Hauptmenü für diesen Spieler öffnen
            
        elif auswahl == 3:  # Programm beenden
            print()
            print("Auf Wiedersehen!")
            break

        else:
            print("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.")

# --------------------------------------------------
# Hauptmenü (nach dem Login)
# --------------------------------------------------

def hauptmenü(name):
    # while-Schleife: das Menü kommt immer wieder, bis man sich ausloggt
    while True:
        spieler = daten.laden()
        eintrag = spieler[name]
        
        print()
        print("=" * 40)
        print("HAUPTMENÜ".center(40))  # .center(40) setzt den Text in die Mitte der Linie
        print("-" * 40)
        print(f"Spieler: {eintrag['name']}")
        print(f"Guthaben: CHF {eintrag['guthaben']}")
        print("-" * 40)
        print("1  Roulette")
        print("2  Statistik")
        print("3  Ausloggen")
        print("=" * 40)

        try:  # versuchen, die Eingabe in eine Zahl umzuwandeln
            auswahl = int(input("Auswahl (1, 2, 3): "))
        except ValueError:  # z.B. "abc" oder nur Enter
            print("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.")
            continue  # Menü nochmals anzeigen

        if auswahl == 1:  # ruft die Funktion runde in roulette.py auf
            while True:  # Endlosschleife, endet nur mit break
                roulette.runde(name)
                wahl = input("Weiterspielen? (j/n): ").strip().lower()
                if wahl != "j":  # alles ausser j heisst: zurück
                    break  # Schleife verlassen, zurück ins Hauptmenü

        elif auswahl == 2:  # ruft die Funktion statistik in konto.py auf
            konto.statistik(name)
            input("Drücke Enter, um zurück zum Hauptmenü zu kommen ")

        elif auswahl == 3:  # zurück zum Startmenü
            print()
            print("Sie wurden ausgeloggt.")
            break

        else:
            print("Ungültige Eingabe, bitte 1, 2 oder 3 eingeben.")


