
def val_not_double(nums):
    for i in range(len(nums)):
        num = nums.pop(0)
        if num in nums:
            return False
        nums.append(num)
    return True   

def val_range(nums):
    for num in nums:
        if num not in range(1,6):
            return False
    return True 