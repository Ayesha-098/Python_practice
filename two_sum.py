def two_sum(nums, target):
    box = {} 
    for spot, number in enumerate(nums): 
        needed = target - number

        if needed in box: 
            return [box[needed], spot] 

        box[number] = spot

    return [] 

nums = [2, 7, 11, 15]
target = 9
print(two_sum(nums, target))
