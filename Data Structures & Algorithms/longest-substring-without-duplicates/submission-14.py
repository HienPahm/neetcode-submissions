class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # My idea is this, we use two pointers and then we just keep iterating through the list, whenever we see an element that already existed, we change our left pointer to the position one upper than the element that already existed, then we remove that element from the list
        if len(s) < 2:
            return len(s)
        l, r = 0, 1
        maxLen = 0
        seenHash = {s[l] : l}

        while r < len(s):
            if s[r] in seenHash:
                popPosition = seenHash.pop(s[r])
                for i in range(l, popPosition):
                    seenHash.pop(s[i])
                l = popPosition + 1
            seenHash[s[r]] = r
            r += 1
            maxLen = max(maxLen, r - l)

        return maxLen
