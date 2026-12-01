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

def change_cards(deck,indexes,hand):
    remove_cards(indexes,hand)
    for i in range(len(indexes)):
        hand.append(get_cards(deck))
                
def remove_cards(indexes,cards):
    indexes = sorted(indexes,reverse=True)
    list_indexes = [i - 1 for i in indexes]
    for i in list_indexes:
        cards.pop(i)