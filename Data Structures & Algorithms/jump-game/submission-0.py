class Solution:
    def canJump(self, nums: List[int]) -> bool:
        """
        input: array nums
        output: bool - if you can reach the end
        greedy - shift the goal each time

        nums = [1,2,0,1,0]
                0 1 2 3 4
        goal = 4
        i = 4


        
        """
        goal = len(nums) - 1

        for i in range(len(nums) - 1, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        return True if goal == 0 else False
                

        