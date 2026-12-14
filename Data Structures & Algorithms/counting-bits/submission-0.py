class Solution:
    def countBits(self, n: int) -> List[int]:
        def countBit(n):
            res = 0
            while n:
                res += 1 if n & 1 else 0
                n >>= 1
            return res
        return [countBit(i) for i in range(n + 1)]
        