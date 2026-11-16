class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        s = str(num)
        res = 0
        for i in range(0, len(s)-k+1):
            d = int(s[i:i+k])
            if d != 0 and num % d == 0:
                res += 1
        return res
