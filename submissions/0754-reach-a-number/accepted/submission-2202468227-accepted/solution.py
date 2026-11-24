class Solution:
    def reachNumber(self, target: int) -> int:
        target = abs(target)
        k = ceil((-1+sqrt(1+8*target))/2)
        if (k*(k+1)//2 - target) & 1:
            return k+1 + (k&1)
        return k
