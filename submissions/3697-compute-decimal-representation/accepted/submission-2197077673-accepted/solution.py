class Solution:
    def decimalRepresentation(self, n: int) -> List[int]:
        c = 0
        res = []
        while n:
            d = (n%10)*(10**c)
            if d != 0:
                res.append(d)            
            n //= 10
            c += 1
        return res[::-1]
