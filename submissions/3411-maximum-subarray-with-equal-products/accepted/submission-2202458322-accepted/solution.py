from math import gcd, lcm
class Solution:
    def maxLength(self, nums: List[int]) -> int:
        res = 1
        n = len(nums)
        for i in range(n):
            PRODUCT = GCD = LCM = nums[i]
            length = 1
            for j in range(i+1, n):
                length += 1
                PRODUCT *= nums[j]
                GCD = gcd(GCD, nums[j])
                LCM = lcm(LCM, nums[j])
                if PRODUCT == GCD * LCM:
                    res = max(res, length)
        return res
