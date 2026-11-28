class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        left, right = 0, isqrt(c) + 1
        curr = left * left + right * right
        while left <= right:
            if curr == c:
                return True
            if curr > c:
                curr -= right * right
                right -= 1
                curr += right * right
            else:
                curr -= left * left
                left += 1
                curr += left * left
        return False
