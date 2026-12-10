from collections import Counter
class Solution:
    def customSortString(self, order: str, s: str) -> str:
        res = []
        wap = Counter(s)
        for c in order:
            if c in wap:
                for _ in range(wap[c]):
                    res.append(c)
                del wap[c]
        for k, v in wap.items():
            for _ in range(v):
                res.append(k)
        return ''.join(res)
