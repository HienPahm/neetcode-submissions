class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # The hard part of this problem is knowing which numbers to consider for the sequence. Those numbers would be ones that does not have a predecessor.
        seen = set()
        for num in nums:
            seen.add(num)

        # Remember to only check numbers in seen so we don't have to waste time for duplicates
        Maxlength = 0
        for num in seen:
            if num - 1 not in seen:
                length = 1
                current = num + 1
                while current in seen:
                    length += 1
                    current += 1
                Maxlength = max(Maxlength, length)

        return Maxlength
                
