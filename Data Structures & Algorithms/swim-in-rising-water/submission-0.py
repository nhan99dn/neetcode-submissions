from heapq import heappush, heappop
"""
We will use minHeap. starting a grid[-1][-1].

For given node:
    We add all the possible non-visited neighbor to the heap, it will keep track of the next lowest score position, we will iteratively go through this process to reach grid[0][0]. We should be returning the max grid[i][j] along the way.
"""
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        M, N = len(grid), len(grid[0])
        dirs = [[0,-1], [0,1], [1,0], [-1,0]]
        visited, res, h = set(), 0, [(grid[M-1][N-1], M - 1, N - 1)]
        while h:
            #adding all the non visited neighbor
            height, i, j = heappop(h)
            if i == 0 and i==j:
                return max(res, height)
            visited.add((i, j))
            res = max(res, height)
            for dirI, dirJ in dirs:
                newI, newJ = i + dirI, j + dirJ
                if 0 <= newI < M and 0 <= newJ < N and (newI, newJ) not in visited:
                    heappush(h, (grid[newI][newJ],newI, newJ))