class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        N = len(nums)
        fwd, bwd = [1] * N, [1] * N
        product = 1
        for i in range(1, N):
            product *= nums[i - 1]
            fwd[i] = product
        product = 1
        for i in range(N - 2, -1, -1):
            product *= nums[i + 1]
            bwd[i] = product
        return [fwd[i] * bwd[i] for i in range(N)]
