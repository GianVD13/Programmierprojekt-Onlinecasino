
#hier werden Farben und die Einheitliche Darstellung für das gesamte Casino definiert

import os      # für Bildschirm leeren
import random  # für die Animation der rollenden Kugel
import time    # für kurze Pausen in der Animation
from hilfsdateien import konstanten # für die Farbnamen

# ANSI-Farbcodes: spezielle Zeichenfolgen, die das Terminal als Farbe versteht
ROT = "\033[91m"
GRUEN = "\033[92m"
GELB = "\033[93m"
FETT = "\033[1m"
RESET = "\033[0m" #schaltet die Farbe wieder aus, also zurück auf die normale Schrift des Terminals

# Hintergrundfarben für die Roulette-Zahlen (weisse Schrift auf farbigem Feld)
FELD_ROT = "\033[97;41m"
FELD_SCHWARZ = "\033[97;40m"
FELD_GRUEN = "\033[97;42m"

BREITE = 40  # Breite aller Linien und Titel


def terminal_vorbereiten():  
    """Nötig für farbiges Terminal beim Programmstart. Nur für Windows System. 
    Parameter: -
    Rückgabe: - """
    os.system("")  

def bildschirm_leeren(): # löscht alles, was im Terminal steht
    """Löscht alles was im Terminal steht. Funktionert mit jedem OS
    Parameter: -
    Rückgabe: - """
    if os.name == "nt":  # "nt" = Windows
        os.system("cls")
    else:  # Mac und Linux
        os.system("clear")

def farbig(text, farbe):  # gibt den Text in der gewünschten Farbe zurück
    """Farbige Text Ausgaben Terminal
    Parameter:
        text (str): Text der farbig sein soll
        farbe (str) Farbcode von oben oder kombiniert wie Fett
    Rückgabe:
        str: Text mit Farbcode"""
    return f"{farbe}{text}{RESET}"

# Bausteine für die Menüs
def titel(text):  # einheitliche Kopfzeile, z.B. titel("HAUPTMENÜ")
    """Zeigt Kopfzeile mit Linien oben und unten an. Text steht in der Mitte, fett und gelb
    Parameter: 
        text (str): Titel Bsp. "Hauptmenü"
    Rückgabe: - """
    print()
    print("=" * BREITE)
    print(farbig(text.center(BREITE), FETT + GELB))
    print("=" * BREITE)

def linie(): 
    """Zeigt eine dünne Trennlinie an.
    Parameter: - 
    Rückgabe: - """
    print("-" * BREITE)


def fehler(text):  # Fehlermeldung in Rot
    """Zeigt eine Fehlermeldung in Rot an.
    Parameter:
        text (str): die Fehlermeldung
    Rückgabe: -"""
    print(farbig(text, ROT))


def erfolg(text):  # Erfolgsmeldung in Grün
    """Zeigt Erfolgsmeldung Grün an
    Parameter:
        text (str): die Erfolgsmeldung
    Rückgabe: -"""
    print(farbig(text, GRUEN))


def weiter(): 
    """Wartet, bis der Spieler Enter drückt.
    Parameter: -
    Rückgabe: -
    """
    input("Drücke Enter, um weiterzufahren ")


def guthaben_farbig(betrag):  # grün ab 100 CHF, sonst rot
    """Macht aus einem Betrag einen farbigen Text. 
    Ab 100 CHF ist der Text grün sonst rot.
    Parameter:
        betrag (int): Guthaben
    Rückgabe 
        (str): Bsp. "CHF 150" in Grün"""
    if betrag >= 100:
        return farbig(f"CHF {betrag}", GRUEN)
    return farbig(f"CHF {betrag}", ROT)



# Roulette-Darstellung

def zahl_feld(zahl, farbname):  # Zahl wie auf dem Roulette-Tisch, z.B. eine rote 14
    """Macht aus einer Roulette-Zahl ein farbiges Feld
    Parameter:
        zahl (int): Roulette Zahl
        farbname (str): "rot", "schwarz" oder "grün" (aus konstanten.py)
    Rückgabe:
        str: die Zahl mit weisser Schrift auf farbigem Hintergrund"""
    if farbname == konstanten.FARBE_ROT:
        feld = FELD_ROT
    elif farbname == konstanten.FARBE_SCHWARZ:
        feld = FELD_SCHWARZ
    else:  # Grün (die 0)
        feld = FELD_GRUEN
    return farbig(f" {zahl} ", feld)


def kugel_rollt():  # kurze Animation, bevor das Ergebnis kommt
    """Zeigt eine kurze Animation der rollenden Kugel. Es werden 15 zufällige Zahlen anzeigt. Immer langsamer, danach die Zahl weg.
    Parameter: -
    Rückkabe: -"""
    for i in range(15):  # 15 zufällige Zahlen nacheinander zeigen
        zufall = random.randint(0, 36)
        print(f"\rDie Kugel rollt ... {zufall:2}", end="")  # \r = an den Zeilenanfang zurück
        time.sleep(0.1 + i * 0.02)  # wird immer etwas langsamer, wie eine echte Kugel
    print("\r" + " " * 40 + "\r", end="")  # Animationszeile mit 40 Leerzeichen überschreiben