class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        """
        input: array nums, int k
        output: int - num of max 1s in a row
        if you can flip at most k 0's

        nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
        output = 6
        
        sliding window with at most k 0's
        as you move right, k -= 1
        when k is (-), the window has too many 0's
        l += 1
        until window is valid
        max window size is the ans
        """

        result = 0
        l = 0

        for r in range(len(nums)):
            if nums[r] == 0:
                k -= 1
                while k < 0:
                    if nums[l] == 0:
                        k += 1
                    l += 1
            result = max(result, r - l + 1)
        return result


