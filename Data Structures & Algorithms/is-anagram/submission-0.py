class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Edge case is do they have the same length?
        # The idea is that create two hash tables containing the key-value pairs of each character and their counts. After that, check if every character in the first hash table exist and has the same count as in the second hash table. If it doesn't once, return False, else when the whole iteration ended, return True. 
        firstHash = {}
        secondHash = {}

        if (len(s) != len(t)) :
            return False

        for i in range(len(s)) :
            if (s[i] not in firstHash) :
                firstHash[s[i]] = 1
            else :
                firstHash[s[i]] += 1
            if (t[i] not in secondHash) :
                secondHash[t[i]] = 1
            else :
                secondHash[t[i]] += 1
        
        for i in range(len(s)) :
            if s[i] not in secondHash :
                return False
            if (firstHash[s[i]] != secondHash[s[i]]) :
                return False

        return True
            