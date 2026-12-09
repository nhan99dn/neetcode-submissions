class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) < 1:
            return 0
        seen = set()
        unique_nums = set(nums)
        max_count = 1
        for num in nums:
            if (num - 1) in unique_nums:
                continue
            # start counting
            max_so_far = 1
            while num + 1 in unique_nums:
                max_so_far += 1
                num += 1
                max_count = max(max_count, max_so_far)
        return max_count