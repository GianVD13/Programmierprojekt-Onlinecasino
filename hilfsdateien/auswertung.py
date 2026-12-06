# ==================================================
# auswertung.py
# Drehen, Farbe bestimmen und eine Runde auswerten
# ==================================================

import random  # Modul für Zufallszahlen
from hilfsdateien import anzeige  # für Farben und Animation
from hilfsdateien import konstanten # für konstante Variablen 


# --------------------------------------------------
# Einstellungen
# --------------------------------------------------

# Alle roten Zahlen (US08). Alle anderen Zahlen ausser 0 sind schwarz.
ROTE_ZAHLEN = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]


# --------------------------------------------------
# Drehen und Farbe
# --------------------------------------------------

def drehen():
    """Dreht das Roulette und bestimmt Gewinnzahl
    Parameter: -
    Rückgabe: 
        int: zufällige Zahl von 0 - 36"""
    zahl = random.randint(0, 36)  # zufällige ganze Zahl von 0 bis und mit 36
    return zahl  # gefallene Zahl zurückgeben


def farbe(zahl): 
    """Bestimmt Farbe einer Roulette Zahl. 0 ist grün. Zahlen in Rote_Zahlen rot, Rest schwarz
    Parameter:
        zahl (int): gedrehte Zahl 0 - 36
    Rückgabe:
        str: "grün", "rot" oder "schwarz" (aus konstanten.py)"""
    if zahl == 0:  # die 0 ist grün
        return konstanten.FARBE_GRUEN
    elif zahl in ROTE_ZAHLEN:  # steht die Zahl in der Liste der roten Zahlen?
        return konstanten.FARBE_ROT
    else:  # alle anderen Zahlen sind schwarz
        return konstanten.FARBE_SCHWARZ


# --------------------------------------------------
# Auszahlung einer Wette
# --------------------------------------------------

def auszahlung(wette, zahl): 
    """Berechnet wie viel eine Wette auszahlt
    - Wette auf eine Zahl: Einsatz x 36 (z.B. CHF 10 -> CHF 360)
    - Rot, Schwarz, Gerade, Ungerade: Einsatz x 2 (z.B. CHF 10 -> CHF 20)
    - Bei der 0 verlieren alle Wetten ausser die Wette auf die 0.
    Parameter:
        wette (dict): eine Wette Bsp. {"auf": "rot", "einsatz": 10}
        zahl (int): die gefallende Gewinnzahl 0 - 36
    Rückgabe:
        int: die Auszahlung in CHF, 0 wenn verloren. 
    Fehler:
        ValueError: wenn bei "auf" etwas Unbekanntes steht """
    auf = wette["auf"]  # worauf gesetzt wurde, z.B. 17 oder "rot"
    einsatz = wette["einsatz"]  # wie viel gesetzt wurde, z.B. 10

    if isinstance(auf, int):  # Wette auf eine Zahl: 35:1 + Einsatz (CHF 10 -> CHF 360)
        return einsatz * 36 if auf == zahl else 0

    if zahl == 0:  # bei 0 verlieren alle einfachen Chancen
        return 0

    if auf in (konstanten.FARBE_ROT, konstanten.FARBE_SCHWARZ):
        gewonnen = farbe(zahl) == auf
    elif auf == konstanten.WETTE_GERADE:
        gewonnen = zahl % 2 == 0
    elif auf == konstanten.WETTE_UNGERADE:
        gewonnen = zahl % 2 == 1
    else:
        raise ValueError(f"Unbekannte Wette: {auf!r}")

    return einsatz * 2 if gewonnen else 0  # einfache Chance: 1:1 (CHF 10 -> CHF 20)

# --------------------------------------------------
# Ganze Runde auswerten
# --------------------------------------------------

def auswerten(spieler, name, wetten, zahl): 
    """Wertet eine ganze Runde aus und zeigt Ergebnis an.
    Zeigt die Animation und die Gewinnzahl, dann für jede Wette "gewonnen" oder "verloren". Danach werden Guthaben und (Spiele, Gewinne, Verluste) des Spielers angepasst.
    Parameter:
        spieler (dict): alle Spieler aus Spielerdatei
        name (str): Benutzername des aktuellen Spielers
        wetten (list): alle Wetten dieser Runde. Jede Wette ein Dict wie {"auf": "rot", "einsatz": 10}
        zahl (int): die gefallene Zahl 0 - 36
    Rückgabe: - Jedoch wird das dict spieler angepasst (Guthaben und Statistik) """
    anzeige.bildschirm_leeren()
    anzeige.titel("ERGEBNIS")
    anzeige.kugel_rollt()
    print(f"Die Kugel fällt auf: {anzeige.zahl_feld(zahl, farbe(zahl))} ({farbe(zahl).capitalize()})")
    anzeige.linie()

    gesetzt = 0  # Summe aller Einsätze dieser Runde
    ausbezahlt = 0  # Summe aller Auszahlungen dieser Runde

    for wette in wetten:  # jede Wette einzeln anschauen
        betrag = auszahlung(wette, zahl)  # wie viel bekommt man für diese Wette?
        auf = wette["auf"]  # für die Ausgabe
        einsatz = wette["einsatz"]  # für die Ausgabe

        if betrag > 0:  # Wette hat gewonnen
            anzeige.erfolg(f"  CHF {einsatz} auf {auf}: gewonnen, du bekommst CHF {betrag}")  # grün
        else:  # Wette hat verloren
            anzeige.fehler(f"  CHF {einsatz} auf {auf}: verloren")  # rot

        gesetzt = gesetzt + einsatz  # Einsatz dazuzählen
        ausbezahlt = ausbezahlt + betrag  # Auszahlung dazuzählen

    # neues Guthaben: Einsätze weg, Auszahlungen dazu
    spieler[name]["guthaben"] = spieler[name]["guthaben"] - gesetzt + ausbezahlt

    # Statistik (US10): eine Drehung = ein Spiel, egal wie viele Wetten
    spieler[name]["spiele"] = spieler[name]["spiele"] + 1
    if ausbezahlt > gesetzt:  # mehr zurückbekommen als gesetzt = Gewinn
        spieler[name]["gewinne"] = spieler[name]["gewinne"] + 1
    else:  # sonst = Verlust
        spieler[name]["verluste"] = spieler[name]["verluste"] + 1

    neues_guthaben = spieler[name]["guthaben"]  # für die Ausgabe
    anzeige.linie()
    print(f"Neues Guthaben: {anzeige.guthaben_farbig(neues_guthaben)}")  # grün ab 100, sonst rot
    anzeige.linie()
