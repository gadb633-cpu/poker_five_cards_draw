from game.round import play_round

def play_game():
    counter = 0
    while counter != 10:
        DECK_PLAYER = []
        DECK_COMPUTER = []
        DECK = []
        CARDS = {2:2,3:3,4:4,5:5,6:6,7:7,8:8,9:9,10:10,11:"J",12:"Q",13:"K",14:"A"}
        play_round(DECK,CARDS,DECK_PLAYER,DECK_COMPUTER)
        counter +=1