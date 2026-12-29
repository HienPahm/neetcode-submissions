class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not self.isAlphanum(s[l]):
                l += 1
                continue
            while r > l and not self.isAlphanum(s[r]):
                r -= 1
                continue
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1

        return True
    



    def isAlphanum(self, s: str) -> bool:
        asciiNum = ord(s)

        if (ord('a') <= asciiNum <= ord('z')
        or ord('A') <= asciiNum <= ord('Z')
        or ord('0') <= asciiNum <= ord('9')):
            return True

        return False