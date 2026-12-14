class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res, tmp = len(nums), 0
        for num in nums:
            res ^= num ^ tmp
            tmp += 1
        return res