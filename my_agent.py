import copy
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

        # def their_hand(percepts):
        #     card_numbers = list(range(1, 18))
        #     cards_so_far = [card[0] for card in percepts[0]]
        #     table_cards = [card[0] for row in percepts[1] for card in row]
        #     cards_so_far.extend(table_cards)
        #     remaining_cards = [c for c in card_numbers if c not in cards_so_far]
        #     return [ remaining_cards]
        
        # Simulate opponent hand by sampling unseen cards
        board_cards = [card for row in table for card in row]
        seen_cards = [card for card in my_hand + board_cards]
        enemy_hand = [card for card in self.deck if card not in seen_cards]
        


        def evaluate_state(my_score, opp_score, table, xth_card_takes):
            score_diff = (my_score - opp_score) * 1000


            risk_penalty = 0
            for row in table:
                row_points = sum(c[1] for c in row)
                cards_needed = xth_card_takes - len(row)
                if cards_needed == 1:
                    risk_penalty += row_points *500
                elif cards_needed == 2:
                    risk_penalty += row_points *200

            return score_diff - risk_penalty

        
        

        def MiniMax(state, maximize, depth, alpha=float(-np.inf), beta=float(np.inf)):
            my_hand, enemy_hand, table, my_score, opp_score = state

            if depth == 0 or not my_hand or not enemy_hand:
                return None, evaluate_state(my_score, opp_score, table, self.xth_card_takes)

            best_action = None

            if maximize:
                best_value = float(-np.inf)
                # cards must play simultaneously
                for my_card in my_hand:
                    for opp_card in enemy_hand:
                        # new decks
                        new_my_hand = [c for c in my_hand if c != my_card]
                        new_opp_hand = [c for c in enemy_hand if c != opp_card]
                        new_table = copy.deepcopy(table)
                        new_my_score = my_score
                        new_opp_score = opp_score

                        # Determine who goes first based on card values
                        if my_card < opp_card:
                            # if I go first
                            new_table, points, _ = table_resolve(new_table, my_card, self.xth_card_takes)
                            new_my_score += points
                            new_table, points, _ = table_resolve(new_table, opp_card, self.xth_card_takes)
                            new_opp_score += points
                        else:
                            # if th Opponent goes first
                            new_table, points, _ = table_resolve(new_table, opp_card, self.xth_card_takes)
                            new_opp_score += points
                            new_table, points, _ = table_resolve(new_table, my_card, self.xth_card_takes)
                            new_my_score += points

                        
                        _, value = MiniMax(
                            (new_my_hand, new_opp_hand, new_table, new_my_score, new_opp_score),
                            False, depth - 1, alpha, beta
                        )

                        if value > best_value:
                            best_value = value
                            best_action = my_card
                            alpha = max(alpha, best_value)
                        if beta <= alpha:
                            break
                    if beta <= alpha:
                        break
                    
                return best_action, best_value

            else:
                best_value = float(np.inf)
                # Opponent tries all pairs of their card and my card
                for opp_card in enemy_hand:
                    for my_card in my_hand:
                        new_my_hand = [c for c in my_hand if c != my_card]
                        new_opp_hand = [c for c in enemy_hand if c != opp_card]
                        new_table = copy.deepcopy(table)
                        new_my_score = my_score
                        new_opp_score = opp_score

                        if opp_card < my_card:
                            # Opponent goes first
                            new_table, points, _ = table_resolve(new_table, opp_card, self.xth_card_takes)
                            new_opp_score += points
                            new_table, points, _ = table_resolve(new_table, my_card, self.xth_card_takes)
                            new_my_score += points
                        else:
                            # I go first
                            new_table, points, _ = table_resolve(new_table, my_card, self.xth_card_takes)
                            new_my_score += points
                            new_table, points, _ = table_resolve(new_table, opp_card, self.xth_card_takes)
                            new_opp_score += points

                        _, value = MiniMax(
                            (new_my_hand, new_opp_hand, new_table, new_my_score, new_opp_score),
                            True, depth - 1, alpha, beta
                        )

                        if value < best_value:
                            best_value = value
                            beta = min(beta, best_value)
                        if beta <= alpha:
                            break
                    if beta <= alpha:
                        break
                    
                return None, best_value





        best_card, _ = MiniMax((my_hand, enemy_hand, table, 0, 0), True, 3)
        if best_card is None:
            best_card = my_hand[0]

        return best_card[0]
