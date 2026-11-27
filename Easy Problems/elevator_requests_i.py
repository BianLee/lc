class Solution:
    def elevatorRequests(self, n: int, requests: list[int]) -> int:
        
        currPosition = 0
        ans = 0
        for i in range(len(requests)):
            ans += abs(requests[i]-currPosition)
            currPosition = requests[i]
        return ans
