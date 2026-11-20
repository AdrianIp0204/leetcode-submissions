class Solution:
    def reverseByType(self, s: str) -> str:
        special = {'!','@','#','$','%','^','&','*','(',')'}
        ch, sp = [], []
        res = []
        for c in s:
            if c in special:
                sp.append(c)
            else:
                ch.append(c)

        for c in s:
            if c in special:
                res.append(sp.pop())
            else:
                res.append(ch.pop())

        return ''.join(res)
