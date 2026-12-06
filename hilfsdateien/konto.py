# ==================================================
# konto.py
# Registrieren, Login und Statistik der Spieler
# ==================================================

from hilfsdateien import anzeige  # für Titel, Linien und farbige Meldungen
from hilfsdateien import daten


# --------------------------------------------------
# Registrieren
# --------------------------------------------------

def registrieren():
    """Erstellt einen neuen Spieler.
    Fragt Benutzername und Passwort hab, beide müssen gültig sein. Mit Eingabe 1 wird abgebrochen. Spieler startet mit 100 CHF und wird in spieler.txt geschrieben. 
    Parameter: -
    Rückgabe: - """
    anzeige.titel("REGISTRIEREN")

    # Benutzername eingeben
    print("Zum abbrechen 1 eingeben")
    print("Benutzername muss mindestens zwei Zeichen lang sein.")
    benutzername = input("Gib deinen neuen Benutzernamen ein: ")

    spieler = daten.laden()

    while True:
        if benutzername == "1":
            anzeige.fehler("Registrierung abgebrochen")
            return
        elif len(benutzername) < 2:
            anzeige.fehler("Benutzername zu kurz")
        elif benutzername.lower() in spieler:
            anzeige.fehler("Benutzername bereits vorhanden")
        else:
            break
        benutzername = input("Gib deinen neuen Benutzernamen ein: ")
        
    anzeige.linie()

    # Passwort eingeben
    print("Zum abbrechen 1 eingeben")
    print("Passwort muss mindestens 6 Zeichen lang sein.")
    passwort = input("Gib dein neues Passwort ein: ")

    while True:
        if passwort == "1":
            anzeige.fehler("Registrierung abgebrochen")
            return
        elif len(passwort) < 6:
            anzeige.fehler("Passwort zu kurz")
        else:
            break
        passwort = input("Gib dein neues Passwort ein: ")

    # neuen Spieler ins Dictionary eintragen
    spieler[benutzername.lower()] = {
        "name": benutzername,
        "passwort": passwort,
        "guthaben": 100,
        "spiele": 0,
        "gewinne": 0,
        "verluste": 0,
    }

    daten.speichern(spieler)  # Spieler in die Datei speichern

    anzeige.bildschirm_leeren()
    anzeige.linie()
    anzeige.erfolg("Benutzer erstellt.")
    print("Startguthaben: CHF 100")
    anzeige.linie()


# --------------------------------------------------
# Login
# --------------------------------------------------

def login():
    """Meldet einen Spieler an
    Fragt den Benutzername ab, muss existieren. Danach Passwort muss übereinstimmen. Mit 1 Abbruch
    Paramter: -
    Rückgabe:
        str: Benutzernamen in kleinbuchstaben
        None: wenn abgebrochen"""
    anzeige.titel("LOGIN")

    spieler = daten.laden()

    # Benutzername prüfen
    print("Zum abbrechen 1 eingeben")
    benutzer_eingabe = input("Gib deinen Benutzernamen ein: ")


    while True:
        if benutzer_eingabe == "1":
            anzeige.fehler("Login abgebrochen")
            return
        elif benutzer_eingabe.lower() not in spieler:
            anzeige.fehler("Login fehlgeschlagen, Benutzer nicht vorhanden.")
        else:
            break
        benutzer_eingabe = input("Gib deinen Benutzernamen ein: ")

    name = benutzer_eingabe.lower()        
    # Passwort prüfen
    print("Zum abbrechen 1 eingeben")
    passwort_eingabe = input("Gib dein Passwort ein: ")

    while True:
        if passwort_eingabe == "1":
            anzeige.fehler("Login abgebrochen")
            return
        elif passwort_eingabe != spieler[name]["passwort"]:
            anzeige.fehler("Passwort falsch.")
        else:
            break
        passwort_eingabe = input("Gib dein Passwort ein: ")

    anzeige.linie()
    anzeige.erfolg("Login erfolgreich.")
    return name


# --------------------------------------------------
# Statistik
# --------------------------------------------------

def statistik(name):
    """Zeigt die Statistik des eingeloggten Spielers an.
    Zeigt Name, Guthaben, Anzahl Spiele, Gewinne und Verluste.
    Parameter:
        name (str): Benutzername in Kleinbuchstaben
    Rückgabe: -"""
    spieler = daten.laden()
    anzeige.titel("STATISTIK")
    eintrag = spieler[name]  # nur die Daten des eingeloggten Spielers
    print(f"Spieler:       {eintrag['name']}")
    print(f"Guthaben:      {anzeige.guthaben_farbig(eintrag['guthaben'])}")
    print(f"Anzahl Spiele: {eintrag['spiele']}")
    print(f"Gewinne:       {eintrag['gewinne']}")
    print(f"Verluste:      {eintrag['verluste']}")
    anzeige.linie()
