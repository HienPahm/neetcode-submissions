class Solution:
    def trap(self, height: List[int]) -> int:
        # Maybe we use two pointers? That both start from the left side? The first pointer will be stationary, the next pointer will move and whenever it finds a line taller than the one at the first pointer, it will stop and add the water along the way, then reset the first and second pointer. The way to calculate the water along the way is to keep an array of heights along the way, at the end, we take the min of the two pillars and minus all the heights along the way, then sum them up
        if len(height) == 1:
            return 0
            
        first, second = 0, 1
        total = 0
        maxRight = height[second]
        position = second
        possibleLines = []

        while second < len(height):
            if height[second] >= maxRight:
                maxRight = height[second]
                position = second

            if height[second] >= height[first] or second == len(height) - 1:
                minPillar = min(maxRight, height[first])
                for i in range(first + 1, position):
                    if (minPillar - height[i]) > 0:
                        total += minPillar - height[i]
                first = position 
                second = first + 1
                maxRight = 0
                position = second
                continue

            second += 1

        return total

            

                    