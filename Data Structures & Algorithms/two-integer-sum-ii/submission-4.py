class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        """
        input: array numbers, sorted
        output: indices of nums that add to target
        """

        l, r = 0, len(numbers) - 1

        while r > l:
            value = numbers[r] + numbers[l]
            if value == target:
                return [l+1, r+1]
            elif value > target:
                r -= 1
            else:
                l += 1
        r -= 1
        l += 1
        