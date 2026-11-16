class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        longest = 0


        for num in nums:
            current = 0
            if (num - 1) not in numset:
                current += 1
                while (num + current) in numset:
                    current += 1
                if current > longest:
                    longest = current

        return longest



