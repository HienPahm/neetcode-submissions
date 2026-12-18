class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Edge case is do they have the same length?
        # The idea is that create two hash tables containing the key-value pairs of each character and their counts. After that, check if every character in the first hash table exist and has the same count as in the second hash table. If it doesn't once, return False, else when the whole iteration ended, return True. 
        firstHash = {}
        secondHash = {}

        if (len(s) != len(t)) :
            return False

        for i in range(len(s)) :
            firstHash[s[i]] = firstHash.get(s[i], 0) + 1
            secondHash[t[i]] = secondHash.get(t[i], 0) + 1
        
        for char in firstHash :
            if (char not in secondHash) :
                return False
            if (firstHash[char] != secondHash[char]) :
                return False

        return True
            