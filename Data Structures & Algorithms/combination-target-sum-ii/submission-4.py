class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def dfs(i, cur, count):
            if count == target:
                res.append(cur.copy())
                return
            if i >= len(candidates) or count > target:
                return
            
            # add current candidate
            cur.append(candidates[i])
            dfs(i + 1, cur, count + candidates[i])
            cur.pop()
            # do not add current candidate
            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            dfs(i + 1, cur, count)
        dfs(0, [], 0)
        return [list(combo) for combo in res]
