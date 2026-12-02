class Solution(object):
    def singleNumber(self, nums):

        freq = {}

        for i in range(len(nums)):
            if nums[i] in freq :
                freq[nums[i]] += 1

            else:
                freq[nums[i]] = 1

        for num in freq:
            if freq[num] == 1:
                return num            

        
        