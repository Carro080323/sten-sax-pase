import random

def computer_move():
    # Datorn väljer ett tal mellan 1 och 3
    move_number = random.randint(1, 3)
    
    if move_number == 1:
        return "Sten"
    elif move_number == 2:
        return "Sax"
    else:
        return "Påse"

def winner(player, computer):
    # avgör vem som vinner

    if player == computer:
        return "draw"

    if (player == "Sten" and computer == "Sax") or \
       (player == "Sax" and computer == "Påse") or \
       (player == "Påse" and computer == "Sten"):
        return "win"

    return "lose"


def hand(choice):
    # ASCII händer

    hands = {
        "Sten": """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""",
        "Sax": """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""",
        "Påse": """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""
    }

    return hands.get(choice, "")