from collections import defaultdict
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        h = defaultdict(list)
        for size in range(1, len(nums) + 1):
            for i, num in enumerate(nums):
                if num not in h and size == 1:
                    h[num].append([num])
                    continue
                for j in range(i+1,len(nums)):
                    cc = h[nums[j]]
                    for p in cc:
                        if len(p) > size - 1:
                            break
                        # add new perm lenth of `size`
                        if len(p) == size - 1:
                            h[num].append([num] + p)
        res = [[]]
        for p in h.values():
            res.extend(p)
        return res
