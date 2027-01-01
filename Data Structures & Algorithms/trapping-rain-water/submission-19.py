class Solution:
    def trap(self, height: List[int]) -> int:
        # Brute force: For each position, we find the amount of water it can hold by scanning the whole list and finding its highest pillars from both sides
        # Optimized: Compare the left and right pillar, whichever pillar is shorter, we can safely add that position's water because the right pillar has guaranteed that the position can held that amount of water
        l, r = 0, len(height) - 1
        maxLeft, maxRight = 0, 0
        total = 0

        while l < r:
            if height[l] < height[r]:
                maxLeft = max(maxLeft, height[l])
                total += maxLeft - height[l]
                l += 1
            else:
                maxRight = max(maxRight, height[r])
                total += maxRight - height[r]
                r -= 1

        return total
