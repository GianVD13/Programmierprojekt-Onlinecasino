# ==================================================
# daten.py
# Spieler aus spieler.txt laden und wieder speichern
# ==================================================
from hilfsdateien import anzeige  # für Fehlermeldungen
DATEI = "hilfsdateien/spieler.txt"  # Pfad zur Datei, nur hier festgelegt (Programm aus dem Hauptordner starten)
ZAHLEN_DATEI = "hilfsdateien/letzte_zahlen.json" # Pfad zur json Datei
import json 

# --------------------------------------------------
# Eine Zeile umwandeln
# --------------------------------------------------

def zeile_verarbeiten(zeile):  # macht aus einer Textzeile ein Spieler-Dictionary
    """Macht aus einer Zeile der Spielerdaten ein Spieler Dictionary
    Zeile muss so aussehen: "Ruben;geheim1;100;0;0;0"
    (Name;Passwort;Guthaben;Spiele;Gewinne;Verluste)
    Parameter:
        zeile (str): eine Zeile aus spieler.txt
    Rückgabe:
        dict: der Spieler, z.B. {"name": "Ruben", "passwort": "geheim1","guthaben": 100, "spiele": 0, "gewinne": 0, "verluste": 0} 
        None: wenn die Zeile leer oder fehlerhaft ist"""
    zeile = zeile.strip()  # entfernt Zeilenumbruch \n und Leerzeichen am Rand
    if zeile == "":  # ist die Zeile leer?
        return None  # dann kein Spieler: None zurückgeben

    teile = zeile.split(";")  # zerlegt die Zeile am Strichpunkt in eine Liste
    if len(teile) != 6:  # verlangt genau 6 Felder
        return None  # falsche Anzahl Felder: Zeile ist fehlerhaft

    name = teile[0]  # 1. Feld: Benutzername
    passwort = teile[1]  # 2. Feld: Passwort
    if name == "":  # ein Spieler ohne Namen ist ungültig
        return None  # leerer Name: Zeile ist fehlerhaft

    try:  # versuchen, die vier Zahlenfelder umzuwandeln
        guthaben = int(teile[2])  # 3. Feld: Guthaben als ganze Zahl
        spiele = int(teile[3])  # 4. Feld: Anzahl Spiele
        gewinne = int(teile[4])  # 5. Feld: Anzahl Gewinne
        verluste = int(teile[5])  # 6. Feld: Anzahl Verluste
    except ValueError:  # z.B. int("abc") geht nicht
        return None  # keine gültige Zahl: Zeile ist fehlerhaft

    eintrag = {  # Dictionary wird gebaut
        "name": name,
        "passwort": passwort,
        "guthaben": guthaben,
        "spiele": spiele,
        "gewinne": gewinne,
        "verluste": verluste,
    }
    return eintrag  # fertigen Spieler zurückgeben


def zeile_erstellen(eintrag):  # macht aus einem Spieler-Dictionary eine Textzeile
    """Macht aus einem Spieler Dict eine Zeile für die txt-file
    Gegenteil von zeile_verarbeiten()
    Parameter:
        eintrag (dict): ein Spieler mit name, passwort, guthaben, spiele, gewinne und verluste
    Rückgabe:
        str: fertige Zeile"""
    zeile = (f"{eintrag['name']};{eintrag['passwort']};{eintrag['guthaben']};"  # Werte mit ; verbinden
             f"{eintrag['spiele']};{eintrag['gewinne']};{eintrag['verluste']}\n")  # \n = neue Zeile am Ende
    return zeile  # z.B. "Ruben;geheim1;100;0;0;0\n"


# --------------------------------------------------
# Laden und Speichern txt
# --------------------------------------------------

def laden():  # liest alle Spieler aus der Datei
    """Liste alle Spieler aus spieler.txt
    Fehlerhafte Zeilen werden übersprungen. Kommt ein Name doppelt vor, zählt nur die erste Zeile. Gibt es die Datei noch nicht, kommt ein leeres Dictionary zurück.
    Parameter: - 
    Rückgabe:
        dict: alle Spieler. Schlüssel = Name in Kleinbuchstaben. Wert = Spieler-Dictionary Bsp.  {"ruben": {"name": "Ruben", "guthaben": 100, ...}} """
    spieler = {}  # leeres Dictionary, Schlüssel = Name in Kleinbuchstaben

    try:  # versuchen, die Datei zu öffnen
        with open(DATEI, "r", encoding="utf-8") as datei:  # "r" = lesen; with schliesst automatisch
            for zeile in datei:  # Datei Zeile für Zeile durchgehen
                eintrag = zeile_verarbeiten(zeile)  # Zeile in Spieler umwandeln
                if eintrag is None:  # war die Zeile fehlerhaft?
                    continue  # dann überspringen, nächste Zeile

                schluessel = eintrag["name"].lower()  # "Ruben" wird zu "ruben"
                if schluessel in spieler:  # gibt es diesen Namen schon?
                    continue  # Duplikat überspringen, die erste Zeile zählt

                spieler[schluessel] = eintrag  # Spieler ins Dictionary legen

    except FileNotFoundError:  # Datei existiert noch nicht (z.B. erster Start)
            pass  #Wird automatisch erstellt. 
    return spieler  # alle gültigen Spieler zurückgeben (oder leeres Dictionary)


def speichern(spieler):  # schreibt alle Spieler in die Datei
    """Schreibt alle Spieler in spieler.txt
    Ganze Datei wird überschrieben. Klappt nicht, dann Fehlermeldung
    Parameter:
        spieler (dict): alle Spieler (von laden() geliefert
    Rückgabe: -)"""
    try:
        with open(DATEI, "w", encoding="utf-8") as datei:  # "w" überschreibt die ganze Datei
            for eintrag in spieler.values():  # jeden Spieler durchgehen (nur die Werte)
                datei.write(zeile_erstellen(eintrag))  # Spieler als Zeile in die Datei schreiben
    except  OSError:
        anzeige.fehler("Spielstand konnte nicht gespeichert werden")
        


# --------------------------------------------------
# Laden und Speichern json
# --------------------------------------------------

def letzte_zahlen_laden():
    """Liest die letzten Gewinnzahlen aus json aus. Falls keine vorhanden, eine leer Liste
    Parameter: -
    Rückgabe: list: die letzten Zahlen, neueste zuerst. """
    try:
        with open(ZAHLEN_DATEI, "r", encoding="utf-8") as datei:
            return json.load(datei) # macht aus [17, 5, 32] eine Python-Liste
    except FileNotFoundError: #Noch keine Runde gespielt. 
        return [] #leer Liste zurück


def zahl_speichern(zahl):
    """Speichert eine Gewinnzahl in das json File ab. Neueste Zahl zuerst. Immer nur die letzten 5
    Parameter:
        zahl (int): die gefallene Gewinnerzahl 0 - 36
    Rückgabe: - """
    try:
        zahlen = letzte_zahlen_laden() # alte Liste holen
        zahlen.insert(0, zahl) # neue Zahl zur Liste hinzufügen, an erster Stelle
        zahlen = zahlen[:5] # Liste auf 5 begrenzen
        with open(ZAHLEN_DATEI, "w", encoding="utf-8") as datei:
            json.dump(zahlen, datei) #Neue Liste in die Datei schreiben
    except OSError:
        anzeige.fehler("Letzte Zahl konnte nicht gespeichert werden")