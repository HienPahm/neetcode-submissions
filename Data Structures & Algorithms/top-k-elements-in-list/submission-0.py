class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # One of my ideas is to create a frequency table. After that, I will sort the table from lowest to highest, and just iterate through it until I get the kth most frequent element

        frequencyHash = {}

        for num in nums : 

            if num not in frequencyHash : 
                frequencyHash[num] = [num, 0]
            
            frequencyHash[num][1] += 1

        frequencyArray = list(frequencyHash.values())

        sortedArray = sorted(frequencyArray,
                            key = lambda entry: entry[1],
                            reverse = True)

        return [entry[0] for entry in sortedArray[:k]]