class Solution:

    def encode(self, strs: List[str]) -> str:
        # To avoid having separators that already exist in the list of strs, we should use the strings' lengths as part of the separator
        return ''.join(str(len(word)) + '#' + word for word in strs)
        

    def decode(self, s: str) -> List[str]:
        # For decoding, we will use the prefix length to determine which part of the string to add in the list as a word
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1

            length = int(s[i:j])
            start = j + 1
            end = start + length

            res.append(s[start:end])
            i = end

        return res




        