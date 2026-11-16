class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        most = 0
        curr = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                curr = prices[r] - prices[l]
                most = max(most, curr)
            else:
                l = r

            r += 1

        return most