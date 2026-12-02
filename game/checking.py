from cards.create_cards import change_cards
from display.shaw_results import shaw_result

def checking_possible_win(counter,player_points,computer_points):
    if (10 - counter) < (player_points-computer_points):
        return True
    elif (10 - counter) < (computer_points-player_points):
        return True
    return False

def check_final_winner(player_points,computer_points):
    if player_points > computer_points:
        shaw_result("player",player_points)
    elif player_points < computer_points:
        shaw_result("computer",computer_points)
    else:
        shaw_result("its draw")
        
def remove_indexes_computer(deck,deck_computer):
    kind = []
    nums = []
    for card in deck_computer:
        kind.append(card[1])
        nums.append(card[0])
    if check_flush(kind):
       return False
    num_double = check_per(nums,2,3,4)
    if not num_double:
        change_cards(deck,[1,2,3],deck_computer)
        return [1,1,1]
    else:
        indexes = []
        for i in range(len(deck_computer)):
            if deck_computer[i][0] not in num_double:
                indexes.append(i+1)
        change_cards(deck,indexes,deck_computer)
        return indexes
            
def check_flush(kind,cards = None):
    new_kind = kind.copy()
    set(new_kind)
    if len(new_kind) == 1:
        return {"level":5,"value":cards}
    return False

def check_per(nums_deck_computer,nums_per,nums_trips=None,nums_quads = None):
    nums = []
    for num in nums_deck_computer:
        counter = nums_deck_computer.count(num)
        if nums_trips != None and nums_quads != None: 
            if counter == nums_quads or counter == nums_trips or counter == nums_per:
                nums.append(num)
        else: 
            if counter == nums_per:
                nums.append(num)
    if nums != []:
        return list(set(nums))
    return False

def check_winner(deck_player,deck_computer,player_points,computer_points):
    player_kind = [card[1] for card in deck_player]
    computer_kind = [card[1] for card in deck_computer]
    player_nums = [card[0] for card in deck_player]
    computer_nums = [card[0] for card in deck_computer]
    player = check_level(player_nums,player_kind,deck_player)
    computer = check_level(computer_nums,computer_kind,deck_computer)
    if player["level"] > computer["level"]:
        add_points(player_points)
        return "player win!!"
    elif computer["level"] > player["level"]:
        add_points(computer_points)
        return "computer win !!"
    else:
        if player["value"] > computer["value"]:
            add_points(player_points)
            return "player win!!"
        elif computer["value"] > player["value"]:
            add_points(computer_points)
            return "computer win !!"
        else:
            return "its draw"
        
def add_points(points):
    points[0] +=1
            
def check_level(nums,kind,deck):
    quads = check_quads(nums)
    if  not quads:
        full_house = check_full_house(nums)
        if not full_house:
            flush = check_flush(kind,deck)
            if not flush:
                trips = check_trips(nums)
                if not trips:
                    two_per = check_two_per(nums)
                    if not two_per:
                        per = check_per(nums,2)
                        if not per:
                            result = sorted(deck,reverse=True)
                            return {"level":1,"value":result}
                        else:
                            return {"level":2,"value":([per[0],per[0]],[num for num in nums if num not in per])}
                    else:
                        return two_per
                else:
                    return trips
            else:
                return flush
        else:
            return full_house
    else:
        return quads                    

def check_quads(nums):
    quads = check_per(nums,4)
    if quads == False:
        return False
    return {"level":7,"value":([quads[0],quads[0],quads[0],quads[0]],[num for num in nums if num not in quads])}

def check_full_house(nums):
    one_per = check_per(nums,2)
    if one_per == False:
        return False
    trips = check_per(nums,3)
    if trips == False:
        return False
    return {"level":6,"value":[(trips[0],trips[0],trips[0]),(one_per[0],one_per[0])]}

def check_trips(nums):
    trips = check_per(nums,3)
    if trips == False:
        return False
    return {"level":4,"value":([trips[0],trips[0],trips[0]],[num for num in nums if num not in trips])}

def check_two_per(nums):
    two_per = check_per(nums,2)
    if  two_per == False or len(two_per) < 2:
        return False
    result = sorted([(two_per[0],two_per[0]),(two_per[1],two_per[1])],reverse=True)
    return {"level":3,"value":(result,[num for num in nums if num not in two_per])}