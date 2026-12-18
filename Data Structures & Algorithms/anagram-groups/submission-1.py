class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # The idea is to use a hash table with tuples as keys. Where the tuples are 26-length array of a word's character count. Then just append it to the right key in the hash if its anagram already existed, if not, initialise it.
        groups = {} 

        for word in strs :
            array = [0] * 26

            for char in word :
                index = ord(char) - ord('a')
                array[index] += 1

            key = tuple(array)

            if key not in groups :
                groups[key] = []

            groups[key].append(word)

        return list(groups.values())
        
