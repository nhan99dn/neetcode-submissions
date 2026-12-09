class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        M, N = len(heights), len(heights[0])
        pac, atl = set(), set()
        dirs = [[0,1], [1,0], [0,-1], [-1,0]]

        def dfs(i, j, visited):
            visited.add((i, j))
            for dirI, dirJ in dirs:
                newI, newJ = i + dirI, j + dirJ
                if (0 <= newI < M
                    and 0 <= newJ < N
                    and (newI, newJ) not in visited
                    and heights[newI][newJ] >= heights[i][j]):
                    dfs(newI, newJ, visited)
        
        # Start from Top (Pacific) and Bottom (Atlantic) borders
        for j in range(N):
            dfs(0, j, pac)
            dfs(M - 1, j, atl)
        
        # start from left (pacific) and right (atlantic) borders
        for i in range(M):
            dfs(i, 0, pac)
            dfs(i, N - 1, atl)
        
        return [(i,j) for (i,j) in pac & atl ]
            