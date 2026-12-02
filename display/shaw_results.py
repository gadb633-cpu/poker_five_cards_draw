
def shaw_cards(name,cards,list_cards):
    print(f'''{name} hand: [1] {list_cards[cards[0][0]]}{cards[0][1]} [2] {list_cards[cards[1][0]]}{cards[1][1]}  [3] {list_cards[cards[2][0]]}{cards[2][1]}  [4] {list_cards[cards[3][0]]}{cards[3][1]}  [5] {list_cards[cards[4][0]]}{cards[4][1]}''')
    
def shaw_opening_message(rounds,player_points,computer_points):
    print(f"Hand {rounds} of 10 | Score: You {player_points} - Computer {computer_points}")

def shaw_result(name,points = None): 
    if points != None:
        print(f'''
            =====Game over=====
            the winner: {name} | Score: {points}
            Congratulations !!!
            ''')
    else:
        print(f'''
            =====Game over=====
            {name} 
              ''')
        
def shaw_cards_replaced(replaced_player,replaced_computer):
    print(f"Cards replaced: you {replaced_player}, computer {replaced_computer}.")