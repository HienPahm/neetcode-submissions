class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Optimizing this by using a hash, and for each iteration we will first check if that element is already seen or not, if it is then we just return True. At the end we return false
        seen = {}
        for num in nums:
            if num in seen:
                return True
            seen[num] = seen.get(num, 0) + 1

        return False
