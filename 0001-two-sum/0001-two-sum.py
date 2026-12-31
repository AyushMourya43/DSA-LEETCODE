class Solution(object):
    def twoSum(self, nums, target):
       
       n = len(nums)
       seen ={}

       for i in range(n):
        need = target - nums[i]

        if need in seen:
            return [seen[need],i] # seen of need konse index p h 
        seen[nums[i]] = i # ye value is index p store krdo 

# brute force
#  for i in range(len(nums)):
#             for j in range(i + 1, len(nums)):
#                 if nums[i] + nums[j] == target:
#                     return [i, j]

 

