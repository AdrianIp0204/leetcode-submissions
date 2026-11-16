class Solution:
    def minChanges(self, n: int, k: int) -> int:
        if n.bit_length() < k.bit_length():
            return -1
        res = 0
        while n:
            if (n&1)^(k&1):
                if not n&1:
                    return -1
                res += 1
            n >>= 1
            k >>= 1
        return res
