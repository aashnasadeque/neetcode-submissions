class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        input: array nums
        output: list of indices that add up to the target
        3
        """

        seen = {}

        for i in range(len(nums)):
            complement = target - nums[i] 
            if complement in seen:
                return [seen[complement], i]
            seen[nums[i]] = i
            
        