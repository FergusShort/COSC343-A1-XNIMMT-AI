import math 
import random 
import numpy as np 
from xnimmt import table_resolve 

agentName = "COSC343 SHOFE999 AGENT007" 

class XNimmtAgent(): 
    def __init__(self, deck, num_rows, max_cards_in_hand, xth_card_takes): 
        self.deck = deck 
        self.num_rows = num_rows 
        self.max_cards_in_hand = max_cards_in_hand 
        self.xth_card_takes = xth_card_takes 

    def AgentFunction(self, percepts): 
        my_hand, table = percepts[0], percepts[1] 

        # Simulate opponent hand by sampling unseen cards and picking 5 randomly 
        def their_hand(percepts): 
            card_numbers = list(range(1, 18)) 
            cards_so_far = [card[0] for card in percepts[0]] 
            table = percepts[1] 

            for row in table: 
                for card in row: 
                    cards_so_far.append(card[0]) 

            remaining_cards = [c for c in card_numbers if c not in cards_so_far] 

            def get_card_value(card_num): 
                if card_num == 8: 
                    return 7 
                values = [] 
                if card_num % 3 == 0: 
                    values.append(2) 
                if card_num % 5 == 0: 
                    values.append(3) 
                if card_num % 7 == 0: 
                    values.append(5) 
                return max(values) if values else 1 

            # Return cards with their assigned values 
            return [(c, get_card_value(c)) for c in random.sample(remaining_cards, min(5, len(remaining_cards)))] 

        def MiniMax(state, maximize, depth): 
            my_hand = state[0] 
            table = state[1] 
            if depth == 0 or len(my_hand) == 0: 
                return None, 0   

            if maximize: 
                best_action, best_value = None, -math.inf 
                for card in my_hand: 
                    new_hand = [c for c in my_hand if c != card]  # simulate new hand 
                    new_table, points, _ = table_resolve(table.copy(), card, 4) 
                    _, nextValue = MiniMax((new_hand, new_table), False, depth - 1) 
                    if points > best_value: 
                        best_value = points 
                        best_action = card 
                return best_action, best_value 

            else:  
                best_value = math.inf 
                for card in their_hand(state): 
                    new_table, points, _ = table_resolve(table.copy(), card, 4) 
                    _, nextValue = MiniMax((my_hand, new_table), True, depth - 1) 
                    if points < best_value: 
                        best_value = points 
                return None, best_value  

        best_card, _ = MiniMax((my_hand, table), True, 3) 
        if best_card is None: 
            best_card = my_hand[0] 

        return best_card[0]
