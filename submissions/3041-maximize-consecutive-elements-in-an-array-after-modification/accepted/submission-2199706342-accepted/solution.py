class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        res = 1
        dp = {}
        
        for num in nums:
            a, b = 1, 1
            if num - 1 in dp:
                a = dp[num - 1] + 1
            
            if num in dp:
                b = dp[num] + 1
                
            dp[num] = max(dp.get(num, 0), a)
            dp[num + 1] = max(dp.get(num + 1, 0), b)
            
            res = max(res, max(dp[num], dp[num + 1]))
        
        return res
