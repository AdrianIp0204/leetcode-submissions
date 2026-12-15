class Solution:
    def countPoints(self, rings: str) -> int:
        r = g = b = 0
        for i in range(0, len(rings), 2):
            if rings[i] == 'R':
                r |= 1 << int(rings[i+1])
            elif rings[i] == 'G':
                g |= 1 << int(rings[i+1])
            else:
                b |= 1 << int(rings[i+1])
        return (r&g&b).bit_count()
