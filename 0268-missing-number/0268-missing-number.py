# class Solution(object):
#     def missingNumber(self, nums):
       
#        n = len(nums)

#        for i in range(n+1):
#            found = False

#            for j in range(n):
#               if nums[j] == i:
#                 found = True
#                 break

#            if found == False:
#                 return i    

class Solution:
    def missingNumber(self, nums):

        n = len(nums)

        expected_sum = n * (n + 1) // 2

        actual_sum = sum(nums)

        return expected_sum - actual_sum
               