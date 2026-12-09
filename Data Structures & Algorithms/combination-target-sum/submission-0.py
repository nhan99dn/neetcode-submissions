class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return
            if i >= len(nums) or total > target:
                return
            
            # choose to add current num[i] to the list of num to tally up
            cur.append(nums[i])
            dfs(i, cur, nums[i] + total)
            cur.pop()
            dfs(i + 1, cur, total)

        dfs(0, [], 0)
        return res

            