class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""

        countTHash = {}
        for char in t:
            countTHash[char] = countTHash.get(char, 0) + 1

        bestLength = float("inf")
        bestStart = 0
        have = 0
        need = len(countTHash)

        l = 0
        countSHash = {}
        for r in range(len(s)):
            char = s[r]
            if char in countTHash:
                countSHash[char] = countSHash.get(char, 0) + 1

                if countSHash[char] == countTHash[char]:
                    have += 1

            while have == need:
                if (r - l + 1) < bestLength:
                    bestStart = l
                    bestLength = r - l + 1

                char = s[l]
                if char in countTHash:
                    countSHash[char] -= 1

                    if countSHash[char] < countTHash[char]:
                        have -= 1

                l += 1

        if bestLength == float("inf"):
            return ""

            
        return s[bestStart:bestStart + bestLength]

