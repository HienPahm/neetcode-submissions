class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # The idea that I have is that we will use two pointers, one at the back and one at the front. For each iteration, we calculate the sum of the numbers at the pointers, if the number is less than the required sum, we increase the left pointer, if the number is more than the required sum, we decrese the right pointer

        l, r = 0, len(numbers) - 1

        while l < r:
            total = numbers[l] + numbers[r]
            if total < target:
                l += 1
            elif total > target: 
                r -= 1
            else:
                return [l + 1, r + 1]

        return [0, 0]