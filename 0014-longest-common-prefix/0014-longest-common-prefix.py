class Solution(object):
    def longestCommonPrefix(self, strs):
        
        reference = strs[0]
        prefix =""

        for i in range(len(reference)):
            match = True

            for j in range(1,len(strs)):
                if i >= len(strs[j]) or reference[i] != strs[j][i]:
                    match = False
                    break
            if match:
                prefix += reference[i]
            else:
                break
        return prefix