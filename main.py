# ==================================================
# Startet das Programm
# ==================================================

from hilfsdateien import anzeige
from hilfsdateien import menu

# --------------------------------------------------
# Programmstart
# --------------------------------------------------

def main():
    anzeige.terminal_vorbereiten() #Farben werden im Terminal eingeschaltet
    menu.startmenü()

if __name__ == "__main__":  # Programm startet nur wenn main.py ausgeführt wird, sprich wenn main importiert wäre würde das Programm nicht starten
    main()       
