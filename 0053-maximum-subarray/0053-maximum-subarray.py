class Solution:
    def maxSubArray(self, nums):

        curr_sum = 0
        max_sum = nums[0]

        for num in nums:

            curr_sum += num

            # Maximum sum update karo
            max_sum = max(max_sum, curr_sum)

            # Agar current sum negative hai toh reset
            if curr_sum < 0:
                curr_sum = 0

        return max_sum