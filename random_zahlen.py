"""Erzeuge zwei Zufallszahlen zwischen 1 und 10.
    Stelle eine Additionsaufgabe mit diesen Zahlen.
    Lese die Antwort des Benutzers ein.
    Gib "Richtig" oder "Falsch" aus.
    Wiederhole die Aufgabe bei "j", sonst beende das Programm."""
import random  # Importiert das Modul 'random', um zufällige Zahlen zu erzeugen

while True:  # Startet eine Endlosschleife, die so lange läuft, bis 'break' kommt
    z1 = random.randint(1,10)  # Erzeugt eine zufällige ganze Zahl zwischen 1 und 10 und speichert sie in z1
    z2 = random.randint(1,10)  # Erzeugt eine weitere zufällige Zahl zwischen 1 und 10 und speichert sie in z2
    r_A = z1 + z2  # Berechnet die richtige Antwort (Summe von z1 und z2) und speichert sie in r_A

    print(f"Frage: Wie viel ist {z1} + {z2}?")  # Gibt die Rechenfrage auf dem Bildschirm aus
    ant = int(input("Deine Antwort: "))  # Liest die Antwort des Spielers ein und wandelt sie in eine Zahl um

    if ant == r_A:  # Prüft, ob die eingegebene Antwort korrekt ist
        print("Richtig")  # Ausgabe, wenn die Antwort korrekt ist
    else:
        print("Falsch")  # Ausgabe, wenn die Antwort falsch ist

    nochmal = input("Möchtest du nochmal spielen? (j/n):  ")  # Fragt den Spieler, ob er noch eine Runde spielen möchte
    if nochmal.lower() != "j":  # Wandelt die Eingabe in Kleinbuchstaben um und prüft, ob sie nicht "j" ist
        print("Programm beenden")  # Gibt eine Nachricht aus, dass das Programm beendet wird
        break  # Beendet die Schleife und somit das Programm



