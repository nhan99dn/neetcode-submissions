class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        cur = n
        while cur != 1:
            if cur in seen:
                return False
            seen.add(cur)
            tmp = 0
            while cur > 0:
                lastDigit = cur % 10
                tmp += lastDigit**2
                cur = cur // 10
            cur = tmp 
        
        return True