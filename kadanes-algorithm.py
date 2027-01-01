class Solution:
    def maxSubArray(self, nums):
        n = len(nums)

        if n == 0:
            return 0

        current_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, n):
            current_sum = max(
                nums[i],
                current_sum + nums[i]
            )

            if current_sum > max_sum:
                max_sum = current_sum

        return max_sum
