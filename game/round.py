from cards.create_cards import create_deck,dealer,change_cards
from display.shaw_results import shaw_cards,shaw_cards_replaced
from helper.inputs import get_nums_to_change
from game.checking import remove_indexes_computer,check_winner

def play_round(deck,cards,deck_player,deck_computer,player_points,computer_points):
    create_deck(deck)
    dealer(deck,deck_player,deck_computer)
    shaw_cards("your",deck_player,cards)
    list_indexes_to_change = get_nums_to_change("Replace up to 3 cards (Enter to keep all) >")
    change_cards(deck,list_indexes_to_change,deck_player)
    shaw_cards("your final",deck_player,cards)
    shaw_cards("computer",deck_computer,cards)
    deck_computer = sorted(deck_computer)
    indexes_computer = remove_indexes_computer(deck,deck_computer)
    shaw_cards("computer",deck_computer,cards)
    if  not indexes_computer:
        indexes_computer = []
    shaw_cards_replaced(len(list_indexes_to_change),len(indexes_computer))
    print(check_winner(deck_player,deck_computer,player_points,computer_points))