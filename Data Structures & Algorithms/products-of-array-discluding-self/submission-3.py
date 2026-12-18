class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # The idea is to use prefix and suffix. Use one output array to first iterate through and get the prefix products. After that, iterate through again to get the final number after multiplying with suffix

        outputArray = [1] * len(nums)

        prefix = nums[0]

        # This is to turn the output Array into an output of prefix products
        for i in range(1, len(nums)) :
            outputArray[i] = prefix 
            prefix *= nums[i]

        suffix = 1

        for i in range(len(nums) - 1, -1, -1) :
            outputArray[i] *= suffix
            suffix *= nums[i]

        return outputArray

        
