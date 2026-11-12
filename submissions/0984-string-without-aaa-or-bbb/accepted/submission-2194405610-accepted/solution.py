class Solution:
    def strWithout3a3b(self, a: int, b: int) -> str:
        res = []
        prev1, prev2 = '', ''
        while a > 0 and b > 0:
            if b >= a:
                if prev1 == 'b' and prev2 == 'b':
                    res.append('a')
                    prev1, prev2 = prev2, 'a'
                    a -= 1
                else:
                    res.append('b')
                    prev1, prev2 = prev2, 'b'
                    b -= 1
            else:
                if prev1 == 'a' and prev2 == 'a':
                    res.append('b')
                    prev1, prev2 = prev2, 'b'
                    b -= 1
                else:
                    res.append('a')
                    prev1, prev2 = prev2, 'a'
                    a -= 1
        
        while a:
            res.append('a')
            a -= 1
        
        while b:
            res.append('b')
            b -= 1

        return ''.join(res)
