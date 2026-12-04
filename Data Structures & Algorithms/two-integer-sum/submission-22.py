class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        input : array nums, and int target
        output: the indices where the sum is the target
        and i != j
        exactly one pair
        return smaller index first

        nums = [3,4,5,6], target = 7 
        seen = {key(number) : value(index)}
        i1: i = 0, n = 3, comp = 4, seen = {3:0}
        i2: i = 1, n = 4, comp = 4, seen = {3:0, 4:1}

        

        """

        seen = {}
        for i, n in enumerate(nums):
            complement = target - n
            if complement in seen:
                return [seen[complement], i]
            seen[n] = i




                
                