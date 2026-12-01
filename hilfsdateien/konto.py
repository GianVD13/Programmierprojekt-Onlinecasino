# ==================================================
# konto.py
# Registrieren, Login und Statistik der Spieler
# ==================================================

from hilfsdateien import daten


# --------------------------------------------------
# Registrieren
# --------------------------------------------------

def registrieren():
    print()
    print("=" * 40)
    print("REGISTRIEREN".center(40))
    print("=" * 40)

    # Benutzername eingeben
    print("Zum abbrechen 1 eingeben")
    print("Benutzername muss mindestens zwei Zeichen lang sein.")
    benutzername = input("Gib deinen neuen Benutzernamen ein: ")

    spieler = daten.laden()

    while True:
        if benutzername == "1":
            print("Registrierung abgebrochen")
            return
        elif len(benutzername) < 2:
            print("Benutzername zu kurz")
        elif benutzername.lower() in spieler:
            print("Benutzername bereits vorhanden")
        else:
            break
        benutzername = input("Gib deinen neuen Benutzernamen ein: ")
        
    print("-" * 40)

    # Passwort eingeben
    print("Zum abbrechen 1 eingeben")
    print("Passwort muss mindestens 6 Zeichen lang sein.")
    passwort = input("Gib dein neues Passwort ein: ")

    while True:
        if passwort == "1":
            print("Registrierung abgebrochen")
            return
        elif len(passwort) < 6:
            print("Passwort zu kurz")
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

    print("-" * 40)
    print("Benutzer erstellt.")
    print("Startguthaben: CHF 100")
    print("=" * 40)


# --------------------------------------------------
# Login
# --------------------------------------------------

def login():
    print()
    print("=" * 40)
    print("LOGIN".center(40))
    print("=" * 40)

    spieler = daten.laden()

    # Benutzername prüfen
    print("Zum abbrechen 1 eingeben")
    benutzer_eingabe = input("Gib deinen Benutzernamen ein: ")


    while True:
        if benutzer_eingabe == "1":
            print("Login abgebrochen")
            return
        elif benutzer_eingabe.lower() not in spieler:
            print("Login fehlgeschlagen, Benutzer nicht vorhanden.")
        else:
            break
        benutzer_eingabe = input("Gib deinen Benutzernamen ein: ")

    name = benutzer_eingabe.lower()        
    # Passwort prüfen
    print("Zum abbrechen 1 eingeben")
    passwort_eingabe = input("Gib dein Passwort ein: ")

    while True:
        if passwort_eingabe == "1":
            print("Login abgebrochen")
            return
        elif passwort_eingabe != spieler[name]["passwort"]:
            print("Passwort falsch.")
        else:
            break
        passwort_eingabe = input("Gib dein Passwort ein: ")

    print("-" * 40)
    print("Login erfolgreich.")
    return name


# --------------------------------------------------
# Statistik
# --------------------------------------------------

def statistik(name):
    spieler = daten.laden()
    print()
    print("=" * 40)
    print("STATISTIK".center(40))
    print("-" * 40)
    print("Spieler:      ", spieler[name]["name"])
    print("Guthaben:      CHF", spieler[name]["guthaben"])
    print("Anzahl Spiele:", spieler[name]["spiele"])
    print("Gewinne:      ", spieler[name]["gewinne"])
    print("Verluste:     ", spieler[name]["verluste"])
    print("=" * 40)
