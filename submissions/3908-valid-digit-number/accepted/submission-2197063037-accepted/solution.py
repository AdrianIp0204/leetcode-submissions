class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        lastD = c = 0
        while n:
            d = n%10
            if d == x:
                c += 1
            lastD = d
            n //= 10
        if c >= 1 and lastD != x:
            return True
        return False
