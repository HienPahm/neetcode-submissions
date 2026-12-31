class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Brute force: For each element, we check the sum of it and every other element in the list until we find the solution
        # Optimized: We use two pointers, one at the start and one at the end. Because the list is already sorted, we check the sum in each iteration, if its lower than the targer sum, we move the left pointer up, else we move the right pointer down.

        l, r = 0, len(numbers) - 1

        while l < r:
            total = numbers[l] + numbers[r]

            if total < target:
                l += 1
            elif total > target:
                r -= 1
            else:
                return [l + 1, r + 1]

        return []