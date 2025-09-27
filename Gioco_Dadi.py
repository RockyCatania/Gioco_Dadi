import random


def tira_dado():
    """Tira un dado e restituisce il risultato."""
    return random.randint(1, 6)


def gioca_partita():
    """Gestisce il gioco tra due giocatori."""
    print("Benvenuti al gioco dei dadi!")

    # Input dei nomi dei giocatori
    giocatore1 = input("Inserisci il nome del Giocatore 1: ")
    giocatore2 = input("Inserisci il nome del Giocatore 2: ")

    punteggio1 = 0
    punteggio2 = 0

    while True:
        input(f"{giocatore1}, premi Invio per tirare il dado...")
        risultato1 = tira_dado()
        print(f"{giocatore1} ha tirato: {risultato1}")
        punteggio1 += risultato1

        input(f"{giocatore2}, premi Invio per tirare il dado...")
        risultato2 = tira_dado()
        print(f"{giocatore2} ha tirato: {risultato2}")
        punteggio2 += risultato2

        print(f"Punteggio totale: {giocatore1}: {punteggio1}, {giocatore2}: {punteggio2}")

        # Chiedi se vogliono continuare a giocare
        continua = input("Vuoi continuare a giocare? (s/n): ")
        if continua.lower() != 's':
            break

    # Mostra il punteggio finale
    print("\n--- Risultato Finale ---")
    print(f"{giocatore1}: {punteggio1} punti")
    print(f"{giocatore2}: {punteggio2} punti")

    if punteggio1 > punteggio2:
        print(f"{giocatore1} vince!")
    elif punteggio2 > punteggio1:
        print(f"{giocatore2} vince!")
    else:
        print("È un pareggio!")

    print("Grazie per aver giocato!")


if __name__ == "__main__":
    gioca_partita()
