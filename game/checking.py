
def check_flush(deck_computer):
    kind = deck_computer[0][1]
    for k in deck_computer:
        if k[1] == kind:
            continue
        return False
    return True
