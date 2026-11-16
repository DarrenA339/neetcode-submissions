class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)
        localMin, localMax = 1, 1

        for n in nums:
            if n == 0:
                localMin, localMax = 1, 1
                continue
            temp = localMax * n
            localMax = max(n * localMax, n * localMin, n)
            localMin = min(temp, n * localMin, n)
            res = max(res, localMax)
        return res