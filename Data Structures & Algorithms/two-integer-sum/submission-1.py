class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # We go through the list, for each element, we check if the complement of it is inside our storage or not, if it is, we return those pair. If it isn't, we add the new element into our list
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i

        return []