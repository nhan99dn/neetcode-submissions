from itertools import accumulate
from operator import mul

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num_len = len(nums)
        a_product = [1] + list(accumulate(nums, mul))[:num_len - 1] 
        b_product =  list(accumulate(nums[::-1], mul))[::-1][1:num_len] + [1]
        print(a_product, b_product)
        return [a_product[idx] * b_product[idx] for idx in range(num_len)]