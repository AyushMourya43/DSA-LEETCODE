class Solution(object):
    def majorityElement(self, nums):

        n = len(nums)
        majority_element = n // 2

        freq = {}

        for i in range(n):
            if nums[i] in freq:
                freq[nums[i]] += 1
            else:  
                freq[nums[i]] = 1

        for num in freq:
            if freq[num] > majority_element:
                return num


        