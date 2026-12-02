from game.round import play_round
from display.shaw_results import shaw_opening_message,shaw_result
from game.checking import checking_possible_win,check_final_winner

def play_game():
    counter = 1
    player_points = [0]
    computer_points = [0]
    while counter != 11:
        DECK_PLAYER = []
        DECK_COMPUTER = []
        DECK = []
        CARDS = {2:2,3:3,4:4,5:5,6:6,7:7,8:8,9:9,10:10,11:"J",12:"Q",13:"K",14:"A"}
        shaw_opening_message(counter,player_points[0],computer_points[0])
        play_round(DECK,CARDS,DECK_PLAYER,DECK_COMPUTER,player_points,computer_points)
        if checking_possible_win(counter,player_points[0],computer_points[0]):
            check_final_winner(player_points[0],computer_points[0])
            return
        counter +=1
    check_final_winner(player_points[0],computer_points[0]) 