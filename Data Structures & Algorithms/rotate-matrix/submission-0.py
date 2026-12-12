class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        l, r = 0, len(matrix) - 1
        while l < r:
            top, bottom = l, r
            for i in range(r-l):
                # store top left:
                topLeft = matrix[top][l+i]

                #move bottom left to top left
                matrix[top][l+i]=matrix[bottom - i][l]

                #move bottom right to bottom left
                matrix[bottom-i][l] = matrix[bottom][r-i]

                #move top right to bottom left
                matrix[bottom][r-i] = matrix[top+i][r]

                #move top left to top right
                matrix[top+i][r] = topLeft

            l += 1
            r -= 1