class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # Idea is to take the length of s1, after that, we check for each window if it has the same amount of characters as s1

        count1 = {}
        for char in s1:
            count1[char] = count1.get(char, 0) + 1

        l = 0
        count2 = {}
        for r in range(len(s2)):
            count2[s2[r]] = count2.get(s2[r], 0) + 1
            
            if (r - l + 1) > len(s1):
                char = s2[l]
                count2[char] -= 1

                if count2[char] == 0:
                    del count2[char]

                l += 1

            if count1 == count2:
                return True

        return False

