class Solution:
    def maxArea(self, heights: List[int]) -> int:
        highest = 0
        area = 0
        l, r = 0, len(heights) - 1

        while l < r:
            area = (r-l) * min(heights[l], heights[r])
            highest = max(highest, area)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return highest 
        