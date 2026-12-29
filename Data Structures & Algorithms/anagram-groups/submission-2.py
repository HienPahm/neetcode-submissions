class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # We use the 26-length tuple as a key to the storage, whatever string has the same key will be appended to the same list
        groups = {}

        for str in strs:
            array = [0] * 26
            for char in str:
                index = ord(char) - ord('a')
                array[index] += 1

            key = tuple(array)
            if key not in groups:
                groups[key] = []
            groups[key].append(str)

        return list(groups.values())