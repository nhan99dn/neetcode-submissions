class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        # dfs iteratively
        traversed = set()
        M, N = len(board), len(board[0])
        
        def dfs(idx, i, j):
            if idx == len(word):
                return True
            if i < 0 or i >= M or j < 0 or j >= N:
                return False
            if (i, j) in traversed or board[i][j] != word[idx]:
                return False
            traversed.add((i,j))
            found = dfs(idx+1, i, j+1) or dfs(idx+1, i+1, j) or dfs(idx+1, i-1, j) or dfs(idx+1, i, j-1)
            traversed.remove((i,j))
            return found

        for i in range(len(board)):
            for j, ch in enumerate(board[i]):
                if ch != word[0]:
                    continue
                if dfs(0, i, j):
                    return True
        return False
                