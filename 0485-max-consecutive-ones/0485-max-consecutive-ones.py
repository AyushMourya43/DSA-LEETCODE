class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        
        n = len(nums)
        max_count = 0
        count = 0

        for i in range(n):
            if nums[i] == 1:
                count = count + 1
            else :
                count = 0

            if count > max_count:
                max_count = count
                
        return max_count                