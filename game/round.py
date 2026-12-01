from cards.create_cards import create_deck,dealer
from display.shaw_results import shaw_cards

def play_round():
    cards = {2:2,3:3,4:4,5:5,6:6,7:7,8:8,9:9,10:10,11:"J",12:"Q",13:"K",14:"A"}
    deck_player = []
    deck_computer = []
    deck = create_deck()
    dealer(deck,deck_player,deck_computer)
    shaw_cards("your",deck_player,cards)
    
    
    