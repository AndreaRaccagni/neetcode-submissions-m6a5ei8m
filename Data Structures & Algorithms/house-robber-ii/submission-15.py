class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        prev, curr = 0, 0

        for i in range(0, len(nums) - 1):
            prev, curr = curr, max(prev + nums[i], curr)

        max_from_start = max(prev, curr)

        prev, curr = 0, 0
        for i in range(1, len(nums)):
            prev, curr = curr, max(prev + nums[i], curr)

        max_excluding_start = max(prev, curr)

        return max(max_from_start, max_excluding_start)