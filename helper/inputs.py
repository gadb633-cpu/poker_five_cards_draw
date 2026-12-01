from helper.validations import val_not_double,val_range

def get_nums_to_change(msg):
    while True:
        try:
            nums = input(f"{msg}: ").strip().split()
            int_nums = [int(num) for num in nums]
            if not val_not_double(int_nums):
                raise ValueError
            if not val_range(int_nums):
                raise ValueError
            return int_nums
        except ValueError:
            print("Invalid choice. Enter up to 3 different positions from 1 to 5.")
            
print(get_nums_to_change("Replace up to 3 cards (Enter to keep all) >"))        