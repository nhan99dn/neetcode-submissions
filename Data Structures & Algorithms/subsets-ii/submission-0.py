class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()

        def dfs(i, cur):
            res.add(tuple(cur))
            if i == len(nums):
                return
            # choose current num
            cur.append(nums[i])
            dfs(i + 1, cur)
            cur.pop()
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i+=1
            dfs(i + 1, cur)
        dfs(0, [])
        return [list(combo) for combo in res]
