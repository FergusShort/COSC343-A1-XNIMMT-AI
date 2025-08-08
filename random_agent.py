__author__ = "Lech Szymanski"
__organization__ = "COSC343/AIML402, University of Otago"
__email__ = "lech.szymanski@otago.ac.nz"

import random

agentName = "random"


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
        card = random.choice(my_hand)
        card_number, _ = card
        return card_number
