class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        seen = set()

        for num in nums:
            seen.add(num)

        startingNumbers = []
        for num in seen:
            lowerNum = num - 1
            if lowerNum not in seen:
                startingNumbers.append(num)

        maxLen = 0
        for num in startingNumbers:
            position = num
            length = 1
            for num in seen:
                nextNum = position + 1
                if nextNum in seen:
                    length += 1
                    position += 1
                else: 
                    break
            maxLen = max(maxLen, length)

        
        return maxLen
            