class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        front = 0
        m = 0
        for front in range(n):
            back = front+1
            while back<n:
                if (prices[back] - prices[front]) > m:
                    m = (prices[back] - prices[front])
                back+=1
        return m
            
            
    