class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # My idea is this, we start with the left pointer and right pointer. For each iteration, we compare the heights of left pointer and right pointer. Whichever pointer's heights is lower, we will move it closer to the center. 
        l, r = 0, len(heights) - 1  
        maxArea = 0

        while l < r:
            maxArea = max(maxArea, min(heights[l], heights[r]) * (r - l))
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return maxArea