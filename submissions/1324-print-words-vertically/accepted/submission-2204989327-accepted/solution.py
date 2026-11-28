class Solution:
    def printVertically(self, s: str) -> List[str]:
        s = s.split(' ')
        n = len(max(s, key=len))
        res = [[] for _ in range(n)]
        for w in s:
            i = 0
            l = len(w)
            while i < l:
                res[i].append(w[i])
                i += 1
            while i < n:
                res[i].append(' ')
                i += 1
        return [''.join(w).rstrip() for w in res]
