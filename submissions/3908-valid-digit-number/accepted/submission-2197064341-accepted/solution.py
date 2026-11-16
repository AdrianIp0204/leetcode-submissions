class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        n = str(n)
        x = str(x)
        if n.startswith(x):
            return False
        for d in n:
            if d == x:
                return True
        return False
