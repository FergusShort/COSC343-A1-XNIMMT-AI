__author__ = "Lech Szymanski"
__organization__ = "COSC343/AIML402, University of Otago"
__email__ = "lech.szymanski@otago.ac.nz"

import numpy as np
import sys
import readchar


class bcolors:
    RED = '\033[1;30;41m'
    GREEN = '\033[1;30;42m'
    YELLOW = '\033[1;30;43m'
    BLUE = '\033[1;30;44m'
    PURPLE = '\033[1;30;45m'
    CYAN = '\033[1;30;46m'
    ENDC = '\033[0m'


def print_colour_card(number, value):
    if value == 7:
        sys.stdout.write(f"{bcolors.YELLOW}({number}, {value}){bcolors.ENDC}")
    elif value == 5:
        sys.stdout.write(f"{bcolors.RED}({number}, {value}){bcolors.ENDC}")
    elif value == 3:
        sys.stdout.write(f"{bcolors.GREEN}({number}, {value}){bcolors.ENDC}")
    elif value == 2:
        sys.stdout.write(f"{bcolors.BLUE}({number}, {value}){bcolors.ENDC}")
    else:
        sys.stdout.write(f"({number}, {value})")
    sys.stdout.flush()


class XNimmtAgent:
    """
    A class that encapsulates the code dictating the behaviour of the agent
    playing the game of X Nimmt!.
    """

    def __init__(self, deck, num_rows, max_cards_in_hand, xth_card_takes):
        """
        :param deck: list of tuples with (card number, card value) in the deck.
        :param num_rows: number of rows on the table
        :param max_cards_in_hand: number of cards in hand
        :param xth_card_takes: the card that takes the row
        """
        self.deck = deck
        self.num_rows = num_rows
        self.max_cards_in_hand = max_cards_in_hand
        self.xth_card_takes = xth_card_takes

    def AgentFunction(self, percepts):
        """
        Returns the card from hand to play with

        :param percepts: a tuple of three items: (my_hand, table, cards_played), where
            - my_hand: list of cards in hand, each a tuple (card number, card value)
            - table: list of 4 lists of cards on the table
        :return: int - card number from my_hand to play
        """
        my_hand = percepts[0]
        table = percepts[1]

        # Display the table
        sys.stdout.write("  Table:\n")
        for r, row in enumerate(table):
            sys.stdout.write(f"  {r}: ")
            for card_number, card_value in row:
                print_colour_card(card_number, card_value)
                sys.stdout.write(", ")
            sys.stdout.write("\b\b \n")

        # Display hand
        sys.stdout.write("  My hand:")
        for card_number, card_value in my_hand:
            print_colour_card(card_number, card_value)
            sys.stdout.write(", ")
        sys.stdout.write("\b\b \n")

        # Prompt for input
        sys.stdout.write("  _\b")
        sys.stdout.flush()

        action = []
        while True:
            c = readchar.readchar()

            if c == '\x03':
                sys.exit(-1)  # Ctrl+C
            elif c == '\x7f':
                if action:
                    action.pop()
                    sys.stdout.write(" \b\b_\b")
                sys.stdout.flush()
            elif c in ('\r', '\n'):
                if action:
                    card_number = int(''.join(action))
                    card_numbers_hand = list(zip(*my_hand))[0]
                    if card_number in card_numbers_hand:
                        action = card_number
                        break
            elif c.isdigit():
                action.append(c)
                sys.stdout.write(c)
                sys.stdout.write("_\b")
                sys.stdout.flush()

        sys.stdout.write("\r\n")
        sys.stdout.flush()
        return action
