class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # My idea is this, we start with the left pointer and right pointer. For each iteration, we compare the heights of left pointer and right pointer. Whichever pointer's heights is lower, we will move it closer to the center. 
        l, r = 0, len(heights) - 1
        maxWater = 0

        while l < r:
            water = min(heights[l], heights[r]) * (r - l)

            if water > maxWater:
                maxWater = water

            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1

        return maxWater