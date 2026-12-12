class Solution(object):
    def isPalindrome(self, s):
        new_s = ""

        s = s.lower()

        for ch in s:
            if ch.isalnum():
                new_s += ch

        reverse_s = new_s[::-1]

        return new_s == reverse_s