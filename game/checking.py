from cards.create_cards import change_cards

def remove_indexes_computer(deck,deck_computer):
    kind = []
    nums = []
    for card in deck_computer:
        kind.append(card[1])
        nums.append(card[0])
    if check_flush(kind):
       return True
    num = check_per(nums,2)
    if not num:
        nums = sorted(nums)
        change_cards(deck,nums[:3],deck_computer)
    else:
        indexes = []
        for i in range(len(deck_computer)):
            if deck_computer[i][0] != num:
                indexes.append(i)
        change_cards(deck,indexes,deck_computer) 
    return True           
            
def check_flush(kind):
    new_kind = kind.copy()
    set(new_kind)
    if len(new_kind) == 1:
        return True
    return False

def check_per(nums_deck_computer,nums_per):
    for num in nums_deck_computer:
        counter = nums_deck_computer.count(num)    
        if counter == nums_per:
            return num
    return False                          