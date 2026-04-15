from typing import List
def twoSum(nums: List[int], target:int) -> List[int] :
    index = {}
    
    for i, num in enumerate(nums):
        comp = target - num
        
        if comp in index:
            return [index[comp], i]
        index[num] = i
        
    return []
