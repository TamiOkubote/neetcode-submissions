class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        leftPointer = 0
        rightPointer = 1
        max_profit = 0

        while rightPointer < len(prices):
        # Compare buying and selling prices

            if prices[rightPointer] > prices[leftPointer]:
                difference = prices[rightPointer] - prices[leftPointer]
                max_profit = max(max_profit, difference)
            else:
                leftPointer = rightPointer

            rightPointer += 1

        return max_profit