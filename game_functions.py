import random


def computer_move():
    # datorn väljer slumpmässigt
    return random.choice(["Sten", "Påse", "Sax"])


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