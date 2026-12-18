
class Solution(object):
    def frequencySort(self, s):

        freq = {}

        for i in range(len(s)):
            freq[s[i]] = freq.get(s[i], 0) + 1

        sorted_chars = sorted(
            freq,
            key=lambda x: freq.get(x),
            reverse=True
        )

        result = ""

        for ch in sorted_chars:
            result += ch * freq[ch]
        
        return result
