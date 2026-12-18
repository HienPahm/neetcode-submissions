class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # This idea is about using bucket sorting, which is placing elements into separate buckets (based on their counts)

        countHash = {}

        for num in nums :
            countHash[num] = countHash.get(num, 0) + 1

        buckets = [[] for _ in range(len(nums) + 1)]

        for num in countHash : 
            index = countHash[num]
            buckets[index].append(num)

        result = []

        for frequency in range(len(nums), 0, -1) :
            for num in buckets[frequency] :
                result.append(num)

                if len(result) == k :
                    return result