class Solution:
    def reachNumber(self, target: int) -> int:
        target = abs(target)
        k = ceil((-1+isqrt(1+8*target))/2)
        diff = k*(k+1)//2 - target
        if diff & 1:
            return k+1
        return k
