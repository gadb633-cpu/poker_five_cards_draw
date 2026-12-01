import random

def create_deck():
    deck = []
    kinds = ["S","H","D","C"]
    kind = 0
    count = 2
    for i in range(52):
        deck.append((count,kinds[kind]))
        count +=1
        if count ==14:
            count = 2
            kind +=1
    random.shuffle(deck)
    return deck
        