class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        if n == 1:
            return ["()"]
        res = set()
        for pm in self.generateParenthesis(n-1):
            for i in range(n):
                res.add(pm[:i] + "()" + pm[i:])
        return list(res)