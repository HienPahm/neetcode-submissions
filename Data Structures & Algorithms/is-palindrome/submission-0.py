class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = ""
        for char in s:
            if char.isalnum():
                word = word + char

        word = word.lower()
        reverse = word[::-1]

        for i in range(len(word)):
            if word[i] != reverse[i]:
                return False

        return True