class Solution:
    def encode(self, strs: List[str]) -> str:
        # For each str in the list, we will append to its prefix the length and a signal '#' so that it knows when to read the length and where to also capture the word
        return ''.join([str(len(word)) + '#' + word for word in strs])

    def decode(self, s: str) -> List[str]:
        # For the decoding, we will find the '#' signal and then read the length, whenever we are done reading the length, we capture the word inside the result array
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            
            start = j + 1
            length = int(s[i:j])
            end = start + length
            res.append(s[start:end])

            i = end

        return res

        