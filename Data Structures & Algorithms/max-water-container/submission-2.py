class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Brute force: For each position, check with the rest of the positions and compare lengths
        # Optimized: Use two pointers. Whichever left or right pillar is shorter, we move that side's pointer. Because while the distance between two pillars is decreasing, the only way to maximize the area would be to use keep the higher pillar and go in deeper.
        l, r = 0, len(heights) - 1
        maxArea = 0

        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            maxArea = max(maxArea, area)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return maxArea


    # Runtime is O(n)
    # Space is O(1)