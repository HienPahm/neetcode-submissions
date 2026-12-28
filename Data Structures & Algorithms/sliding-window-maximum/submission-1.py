class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # We slide across the list, each time removing an element from behind and adding an element in front. In each iteration, we find the largest key and append it to the result list.

        res = []

        count = {}
        for i in range(k):
            count[nums[i]] = count.get(nums[i], 0) + 1
        res.append(max(count))

        l = 0
        for r in range(k, len(nums)):
            count[nums[r]] = count.get(nums[r], 0) + 1
            count[nums[l]] -= 1

            if count[nums[l]] == 0:
                del count[nums[l]]

            res.append(max(count))

            l += 1

        return res

