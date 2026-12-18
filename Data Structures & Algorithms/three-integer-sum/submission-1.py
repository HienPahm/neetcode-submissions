class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Maybe the idea for this is to check through every single element, and for each element, we set the target to be that element's negative value. After that, we can use Two Sum II way to get the two elements
        nums.sort()
        outputSet = set()
        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, len(nums) - 1
            target = -nums[i]
            while l < r:
                total = nums[l] + nums[r]

                if total < target :
                    l += 1
                elif total > target:
                    r -= 1
                else: 
                    outputSet.add((nums[i], nums[l], nums[r]))
                    l += 1
                    r -= 1

        
        outputArray = []
        for triplet in outputSet:
            outputArray.append(list(triplet))

        return outputArray


            


                