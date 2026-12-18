class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # One more idea I have that can have a pretty decent runtime is that check if the array has 2 or more zeros, if it does, then that means the result array would consist of all zeros. If it only has one zeros, then we can let it keep one reference of the product of the other elements. And if it doesn't have any zeros, then we just do it normally

        frequencyHash = {}

        for num in nums :
            
            frequencyHash[num] = frequencyHash.get(num, 0) + 1

        if 0 not in frequencyHash :
            product = 1

            for i in range(len(nums)) :
                product *= nums[i]

            for i in range(len(nums)) :
                nums[i] = int(product / nums[i])

            return nums

        elif frequencyHash[0] == 1 :

            product = 1
            
            for i in range(len(nums)) :
                if nums[i] != 0 :
                    product *= nums[i]

            for i in range(len(nums)) :
                if nums[i] == 0 :
                    nums[i] = product
                else :
                    nums[i] = 0

            return nums
        else: 
            return [0] * len(nums)
