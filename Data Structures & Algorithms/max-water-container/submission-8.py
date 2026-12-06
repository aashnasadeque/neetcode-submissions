class Solution:
    def maxArea(self, heights: List[int]) -> int:

        """
        input: list of heights
        output: the max area of two heights

        """
        max_area = 0
        l, r = 0, len(heights) - 1

        while r > l:
            area = min(heights[r], heights[l]) * (r - l)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

            max_area = max(max_area, area)
        return max_area
            

            
            






        