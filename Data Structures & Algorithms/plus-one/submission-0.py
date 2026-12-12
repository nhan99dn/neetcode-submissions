class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        c, i = 1, len(digits) - 1
        while i >= 0:
            digits[i] += c
            if digits[i] < 10:
                c = 0
                break
            digits[i] = 0
            c = 1
            i-=1

        return [1] + digits if c == 1 else digits
