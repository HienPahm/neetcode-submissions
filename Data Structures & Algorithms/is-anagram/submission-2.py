class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # We create hashes for both strings, then we check if they have the same elements; and whether those elements have the same count
        if len(s) != len(t):
            return False
        sCount = {}
        tCount = {}
        for i in range(len(s)):
            sCount[s[i]] = sCount.get(s[i], 0) + 1
            tCount[t[i]] = tCount.get(t[i], 0) + 1

        for key in sCount:
            if key not in tCount:
                return False
            if sCount[key] != tCount[key]:
                return False

        return True
        
