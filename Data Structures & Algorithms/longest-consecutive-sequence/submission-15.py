class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        res = 0
        cur = 0
        for num in nums:
            if (num - 1) not in numset:
                cur = 1
                while (num + cur) in numset:
                    cur += 1
                res = max(res, cur)
        return res


