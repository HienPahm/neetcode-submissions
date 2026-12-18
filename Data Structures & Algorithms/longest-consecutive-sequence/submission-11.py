class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # The idea is to find starting numbers of sequences, which are numbers that don't have predecessors. After that, starting finding out the lengths of each sequences, cutting off whenever the successor isn't present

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
            