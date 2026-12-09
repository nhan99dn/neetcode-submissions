class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        seen = set()
        M, N = len(grid), len(grid[0])
        def dfs(i,j):
            if (i,j) in seen:
                return 0
            if i < 0 or i >= M or j < 0 or j >= N:
                return 0
            seen.add((i, j))
            if grid[i][j] == 0:
                return 0
            # on island, keep explore 4 directions
            return 1 + sum([dfs(i+1,j), dfs(i,j+1) ,dfs(i-1,j) ,dfs(i,j-1)])
        
        res = 0
        for i in range(M):
            for j, ch in enumerate(grid[i]):
                if (i, j) in seen or grid[i][j] == 0:
                    seen.add((i,j))
                    continue
                area = dfs(i, j)
                res = max(res, area)
        return res