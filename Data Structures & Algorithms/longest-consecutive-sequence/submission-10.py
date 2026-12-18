class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        seen = set(nums)
        maxLen = 0

        for num in seen:
            if num - 1 in seen: 
                continue
            position = num
            length = 1
            
            while position + 1 in seen:
                length += 1
                position += 1

            maxLen = max(maxLen, length)

        
        return maxLen
            