class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        #max money can rob up until ith house
        prev2, prev1, cur = 0, nums[0], 0
        for i in range(1, len(nums)):
            cur = max(prev1, prev2 + nums[i])
            prev2, prev1 = prev1, cur
        return cur
