class Solution(object):
    def checkInclusion(self, s1, s2):
        k = len(s1)

        for i in range(len(s2) - k + 1):
            substring = s2[i:i+k]

            if sorted(substring) == sorted(s1):
                return True

        return False