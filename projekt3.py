import msvcrt
import os
import game_functions
from bcolors import bcolors

# rensar skärmen
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


# startskärm
def start_screen():
    clear()

    print(bcolors.YELLOW + r"""
__     ___   _ _     _  _____  __  __ __  __ _____ _   _   _____ ___ _     _
\ \   / (_)_(_) |   | |/ / _ \|  \/  |  \/  | ____| \ | | |_   _|_ _| |   | |
 \ \ / /  /_\ | |   | ' / | | | |\/| | |\/| |  _| |  \| |   | |  | || |   | |
  \ V /  / _ \| |___| . \ |_| | |  | | |  | | |___| |\  |   | |  | || |___| |___
   \_/  /_/ \_\_____|_|\_\___/|_|  |_|_|  |_|_____|_| \_|   |_| |___|_____|
 ____ _____ _____ _   _      ____    _    __  __     ____  _   ____  _____
/ ___|_   _| ____| \ | |    / ___|  / \   \ \/ /    |  _ \(o) / ___|| ____|
\___ \ | | |  _| |  \| |    \___ \ / _ \   \  /     | |_) /_\ \___ \|  _|
 ___) || | | |___| |\  |     ___) / ___ \  /  \     |  __/ _ \ ___) | |___
|____/ |_| |_____|_| \_|    |____/_/   \_\/_/\_\    |_| /_/ \_\____/|_____|
""" + bcolors.DEFAULT)

    print("\nInstruktioner:")
    print(bcolors.PURPLE + "1 / R = Sten" + bcolors.DEFAULT)
    print(bcolors.CYAN + "2 / P = Påse" + bcolors.DEFAULT)
    print(bcolors.GREEN + "3 / S = Sax" + bcolors.DEFAULT)

    print(bcolors.YELLOW + "\nN = nytt spel" + bcolors.DEFAULT)
    print(bcolors.RED + "Q = avsluta" + bcolors.DEFAULT)

    print(bcolors.YELLOW + "\nTryck [1 / R], [2 / P] eller [3 / S] för att spela!" + bcolors.DEFAULT)


def main():

    wins = 0
    losses = 0
    draws = 0
    total = 0

    start_screen()

    while True:

        key = msvcrt.getwch().upper()

        # avsluta
        if key == "Q":
            clear()
            print(bcolors.RED + "Spelet avslutas..." + bcolors.DEFAULT)
            break

        # restart
        if key == "N":
            wins = losses = draws = total = 0
            start_screen()
            continue

        moves = {
            "1": "Sten", "R": "Sten",
            "2": "Påse", "P": "Påse",
            "3": "Sax", "S": "Sax"
        }

        # fel knapp
        if key not in moves:
            clear()
            print(bcolors.RED + "Fel knapp, använd 1,2,3 eller R,P,S" + bcolors.DEFAULT)
            continue

        # spelare
        player = moves[key]

        # dator
        computer = game_functions.computer_move()

        # resultat
        result = game_functions.winner(player, computer)

        total += 1
        clear()

        print("Rond", total)

        # DATOR
        print(bcolors.PURPLE + "\nDatorn valde:" + bcolors.DEFAULT)
        print(game_functions.hand(computer))
        print(bcolors.PURPLE + computer + bcolors.DEFAULT)

        # SPELARE
        print(bcolors.CYAN + "\nDu valde:" + bcolors.DEFAULT)
        print(game_functions.hand(player))
        print(bcolors.CYAN + player + bcolors.DEFAULT + "\n")

        # resultat
        if result == "win":
            wins += 1
            print(bcolors.GREEN + "Du vann!" + bcolors.DEFAULT)

        elif result == "lose":
            losses += 1
            print(bcolors.RED + "Du förlorade!" + bcolors.DEFAULT)

        else:
            draws += 1
            print(bcolors.YELLOW + "Oavgjort!" + bcolors.DEFAULT)

        print("\nPoäng:")
        print(bcolors.GREEN + "Vinster:", wins)
        print(bcolors.RED + "Förluster:", losses)
        print(bcolors.YELLOW + "Oavgjorda:", draws)
        print(bcolors.BLUE + "Totala rundor:", total)

        print(bcolors.YELLOW + "\nN = nytt spel" + bcolors.DEFAULT)
        print(bcolors.RED + "Q = avsluta" + bcolors.DEFAULT)


if __name__ == "__main__":
    main()