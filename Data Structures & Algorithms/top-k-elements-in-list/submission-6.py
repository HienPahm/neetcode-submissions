class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # We use bucket sort, which is an array. The indices would be the count of the numbers and the value would be a list containing numbers that have those counts

        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        bucket = [[] for _ in range(len(nums) + 1)] 
        for key, val in count.items():
            bucket[val].append(key)

        res = []
        for i in range(len(nums), 0, -1):
            for num in bucket[i]:
                if len(res) < k:
                    res.append(num)

        return res
                    


