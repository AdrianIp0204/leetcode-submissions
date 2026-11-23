class Solution:
    def minimumFlips(self, n: int) -> int:
        tmp = n
        rev = 0
        while tmp:
            rev = (rev << 1) | (tmp&1)
            tmp >>= 1
        return (n^rev).bit_count()
