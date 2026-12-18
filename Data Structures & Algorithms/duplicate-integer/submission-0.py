class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Initial thinking: I should put every element in the array into a hash table each iteration. While doing that, I also check if that element already exist in the hash. If it is, I return true, if not when the loop ends, return false. 
        hash = {}
        for i in range(len(nums)) :
            if nums[i] in hash : 
                return True
            hash[nums[i]] = 1
        return False
