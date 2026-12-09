class Solution:
    ## [0,0] -> 0 * 3 + 0
    ## [4,8] -> 1 * 3 + 2 = 5
    def getQuaIndex(self, i, j):
        multI = i // 3
        multJ = j // 3
        return multI * 3 + multJ

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row, col, qua = [set() for i in range(9)], [set() for i in range(9)], [set() for i in range(9)]
        for i in range(len(board)):
            for j in range(len(board[i])):
                cur = board[i][j]
                if cur == ".":
                    continue
                quaIndex = self.getQuaIndex(i,j)
                if cur in row[i] or cur in col[j] or cur in qua[quaIndex]:
                    return False
                else:
                    row[i].add(cur)
                    col[j].add(cur)
                    qua[quaIndex].add(cur)
        return True