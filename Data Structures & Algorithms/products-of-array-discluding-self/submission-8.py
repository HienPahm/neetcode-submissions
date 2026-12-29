class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # We create an output array, and we use two loops for it. First loop is we find the prefix of the number, the second is the suffix for it. Then we can get the output by multiplying both.

        output = [1] * len(nums)
        
        prefix = 1
        for i in range(len(nums)):
            output[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            output[i] *= suffix
            suffix *= nums[i]

        return output