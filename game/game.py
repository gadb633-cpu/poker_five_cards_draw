from game.round import play_round

def play_game(deck,cards,deck_player,deck_computer):
    counter = 1
    while counter != 10:
        play_round(deck,cards,deck_player,deck_computer)
        counter +=1
            
            