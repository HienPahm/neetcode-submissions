class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # My idea is this, we use two pointers and then we just keep iterating through the list, whenever we see an element that already existed, we change our left pointer to the position one upper than the element that already existed, then we remove that element from the list
        charSet = set()
        l = 0
        res = 0

        for r in range(len(s)):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[r])
            res = max(res, r - l + 1)

        return res