class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        curr = 0
        best = 0

        while r < len(prices):
            curr = prices[r] - prices[l]
            best = max(best, curr)

            if prices[l] <= prices[r]:
                r += 1
            else:
                l = r
                r += 1
        
        return best


        


        


            

        

        