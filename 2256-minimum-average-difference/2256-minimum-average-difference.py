import math

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        minval = math.inf
        minindex = 0
        lsum = 0
        rsum = sum(nums)
        n = len(nums)

        for i in range(n):
            lsum += nums[i]
            rsum -= nums[i]

            left_avg = lsum // (i + 1)
            # Handle the last index where right side has 0 elements
            right_avg = rsum // (n - i - 1) if i != n - 1 else 0

            val = abs(left_avg - right_avg)

            # Use '<' to keep the smallest index in case of a tie
            if val < minval:
                minval = val
                minindex = i

        return minindex
