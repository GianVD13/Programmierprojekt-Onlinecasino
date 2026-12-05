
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


def terminal_vorbereiten():  # einmal beim Programmstart aufrufen
    os.system("")  # schaltet unter Windows die Farbcodes im Terminal ein

def bildschirm_leeren():  # löscht alles, was im Terminal steht
    if os.name == "nt":  # "nt" = Windows
        os.system("cls")
    else:  # Mac und Linux
        os.system("clear")

def farbig(text, farbe):  # gibt den Text in der gewünschten Farbe zurück
    return f"{farbe}{text}{RESET}"

# Bausteine für die Menüs
def titel(text):  # einheitliche Kopfzeile, z.B. titel("HAUPTMENÜ")
    print()
    print("=" * BREITE)
    print(farbig(text.center(BREITE), FETT + GELB))
    print("=" * BREITE)

def linie():  # dünne Trennlinie
    print("-" * BREITE)


def fehler(text):  # Fehlermeldung in Rot
    print(farbig(text, ROT))


def erfolg(text):  # Erfolgsmeldung in Grün
    print(farbig(text, GRUEN))


def weiter():  # wartet, bis Enter gedrückt wird
    input("Drücke Enter, um weiterzufahren ")


def guthaben_farbig(betrag):  # grün ab 100 CHF, sonst rot
    if betrag >= 100:
        return farbig(f"CHF {betrag}", GRUEN)
    return farbig(f"CHF {betrag}", ROT)



# Roulette-Darstellung

def zahl_feld(zahl, farbname):  # Zahl wie auf dem Roulette-Tisch, z.B. eine rote 14
    if farbname == konstanten.FARBE_ROT:
        feld = FELD_ROT
    elif farbname == konstanten.FARBE_SCHWARZ:
        feld = FELD_SCHWARZ
    else:  # Grün (die 0)
        feld = FELD_GRUEN
    return farbig(f" {zahl} ", feld)


def kugel_rollt():  # kurze Animation, bevor das Ergebnis kommt
    for i in range(15):  # 15 zufällige Zahlen nacheinander zeigen
        zufall = random.randint(0, 36)
        print(f"\rDie Kugel rollt ... {zufall:2}", end="")  # \r = an den Zeilenanfang zurück
        time.sleep(0.1 + i * 0.02)  # wird immer etwas langsamer, wie eine echte Kugel
    print("\r" + " " * 40 + "\r", end="")  # Animationszeile mit 40 Leerzeichen überschreiben