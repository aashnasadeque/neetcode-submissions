class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        input: array heights. heights[i] is the height of ith bar
        output: max area of a container

        height = [1,7,2,5,4,7,3,6]
        36
        [1, 7]
        """
        l, r = 0, len(heights) -1
        max_area = 0

        while r > l:
            area = min(heights[r], heights[l]) * (r - l)
            max_area = max(max_area, area)

            if heights[r] <= heights[l]:
                r -= 1
            else:
                l +=1
            
        return max_area

