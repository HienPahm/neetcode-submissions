class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Brute force: We use three loops to find possible sum that equals to 0. But the time complexity would be cubic
        # Optimized: We sort the array. After that, for each element we use two pointers to find the total would sum up to three. 
        output = []
        nums.sort()

        for i in range(len(nums)):
            l, r = i + 1, len(nums) - 1
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    output.append([nums[i], nums[l], nums[r]])
                    l += 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1

        return output