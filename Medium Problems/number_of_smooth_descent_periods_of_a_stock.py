class Solution:
    def getDescentPeriods(self, prices: list[int]) -> int:
        ansArr = [0] * len(prices)
        for i in range(len(prices)):
            if i == 0:
                ansArr[i] = 1
            elif prices[i-1] - prices[i] == 1:
                ansArr[i] = ansArr[i-1]+1
            else:
                ansArr[i] = 1
        print(ansArr)
        return sum(ansArr)
                
