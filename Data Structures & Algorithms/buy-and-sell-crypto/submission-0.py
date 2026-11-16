class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        most = 0
        current = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                current = prices[r] - prices[l]
                if current > most:
                    most = current
            else:
                l = r
            r += 1
        return most

        

        