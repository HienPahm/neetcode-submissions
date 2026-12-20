class Solution:
    def trap(self, height: List[int]) -> int:
        # Lets try a brute force solution. Firstly, for each element, we use two pointers and find the largest left and right pillar of the element. Based on that we can find the amount of water that will be trapped inside it. 
        prefix = [0] * len(height)
        maxLeft = height[0]
        for i in range(len(height)):
            prefix[i] = maxLeft
            maxLeft = max(maxLeft, height[i])
        suffix = [0] * len(height)
        maxRight = height[len(height) - 1]
        for i in range(len(height) - 1, -1, -1):
            suffix[i] = maxRight
            maxRight = max(maxRight, height[i])
        
        res = 0
        for i in range(1, len(height) - 1):
            minHeight = min(prefix[i], suffix[i])
            if height[i] < minHeight:
                res += minHeight - height[i]

        return res
