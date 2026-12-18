class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # So the idea is you create a hash, and for every iteration you check if theres a complement for i yet that adds to the sum in the hash, if you don't, then put i in the hash and keep iterating. If there is a complement, return , else return False when the loop ends 
        hasSeen = {} 

        for i in range(len(nums)) :
            complement = target - nums[i]
            if complement in hasSeen :
                return [hasSeen[complement], i]
            hasSeen[nums[i]] = i
        
        return None
