class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        m, n = set(), set()
        diff = 0
        for a,b in zip(s1, s2):
            if a != b:
                diff += 1
                if diff > 2:
                    return False
                m.add(a)
                n.add(b)
        if diff == 1:
            return False
        return m == n
