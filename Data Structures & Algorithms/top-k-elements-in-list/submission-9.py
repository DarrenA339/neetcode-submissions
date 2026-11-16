class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freq = [[] for i in range(len(nums) + 1)]
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for n, count in count.items():
            freq[count].append(n)

        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                k -= 1
                if k == 0:
                    return res
            
