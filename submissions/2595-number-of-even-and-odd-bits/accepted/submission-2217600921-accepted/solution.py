class Solution:
    def evenOddBit(self, n: int) -> list[int]:
        res = (n & ((4**(n.bit_length() // 2 + 1) - 1) // 3)).bit_count()
        return [res, n.bit_count() - res]
