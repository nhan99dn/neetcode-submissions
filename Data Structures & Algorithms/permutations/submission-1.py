class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 1:
            return [nums]
        
        res = []
        for i, num in enumerate(nums):
            rest = nums[:i] + nums[i+1:]
            res.extend([num] + perm for perm in self.permute(rest))
        return res