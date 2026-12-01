from game.game import play_game
from db.db import DECK_COMPUTER,DECK_PLAYER,CARDS,DECK

def main(deck,cards,deck_player,deck_computer):
    play_game(deck,cards,deck_player,deck_computer)

if __name__ == "__main__":
    main(DECK,CARDS,DECK_PLAYER,DECK_COMPUTER)