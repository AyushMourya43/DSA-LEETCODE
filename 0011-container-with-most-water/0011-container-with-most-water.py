
class Solution(object):
    def maxArea(self, height):

        left = 0
        right = len(height) - 1

        max_water = 0

        while left < right:

            # Width calculate karo
            width = right - left

            # Dono walls mein smaller height lo
            h = min(height[left], height[right])

            # Current area calculate karo
            area = width * h

            # Maximum water update karo
            max_water = max(max_water, area)

            # Smaller height wale pointer ko move karo
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_water
