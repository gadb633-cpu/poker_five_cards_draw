import random

def create_deck(deck):
    kinds = ["S","H","D","C"]
    kind = 0
    count = 2
    for i in range(52):
        deck.append((count,kinds[kind]))
        count +=1
        if count ==15:
            count = 2
            kind +=1
    random.shuffle(deck)
    return True

def get_cards(deck):
    return deck.pop(0)
        
def dealer(deck,deck_player,deck_computer):
    for i in range(5):
        deck_player.append(get_cards(deck))
        deck_computer.append(get_cards(deck))
    return True

def change_cards(deck,indexes,deck_player=None,deck_computer=None):
    if deck_player != None:
        if remove_cards(indexes,deck_player):
            for i in range(len(indexes)):
                deck_player.append(get_cards(deck))
    if deck_computer != None:
        if remove_cards(indexes,deck_computer):
            for i in range(len(indexes)):
                deck_computer.append(get_cards(deck))
                
def remove_cards(indexes,cards):
    for i in indexes:
        cards.pop(i)
    return True