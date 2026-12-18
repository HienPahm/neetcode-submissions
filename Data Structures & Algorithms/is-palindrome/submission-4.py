class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = ""
        for char in s:
            if char.isalnum():
                word = ''.join([word, char])

        word = word.lower()
        low = 0
        high = len(word) - 1
        while low < high:
            if word[low] != word[high]:
                return False

            low += 1
            high -= 1

        return True