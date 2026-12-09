class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = [set() for i in range(len(board))]
        col = [set() for i in range(len(board[0]))]
        box = [set() for i in range(len(board))]

        for i in range(len(board)):
            for j in range(len(board[0])):
                r,c = i // 3, j // 3
                idx = r * 3 + c * 1
                print(idx, end=" ")
                value = board[i][j]
                if value == ".":
                    continue
                if value in row[i]:
                    return False
                row[i].add(value)
                if value in col[j]:
                    return False
                col[j].add(value)

                # print(i, j, idx)
                if value in box[idx]:
                    return False
                box[idx].add(value)
            print("\n")
        return True



# 0 2 -> 0
# 2 0 -> 0

# 3 0 -> 3
# 0 3 -> 1

# 6 0 -> 6
# 0 6 -> 2

