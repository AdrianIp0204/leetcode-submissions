from math import isqrt
class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        s = str(num)
        divisors = set()
        res = 0
        for i in range(1, math.isqrt(num) + 1):
            if num % i == 0:
                divisors.add(i)
                divisors.add(num // i)
        for i in range(0, len(s)-k+1):
            if int(s[i:i+k]) in divisors:
                res += 1
        return res
