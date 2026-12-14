class Solution:
    def rob(self, nums: List[int]) -> int:
        def helper(numbers):
            rob1, rob2 = 0, 0
            for num in numbers:
                newRob = max(rob1, rob2 + num)
                rob2, rob1 = rob1, newRob
            return rob1
        return max(nums[0], helper(nums[:-1]), helper(nums[1:]))
                