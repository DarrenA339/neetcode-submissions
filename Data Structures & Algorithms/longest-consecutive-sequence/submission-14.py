class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        res = 0

        for num in nums:
            if (num - 1) not in numset:
                counter = 1
                while num + counter in numset:
                    counter += 1
                res = max(counter, res)

        return res

