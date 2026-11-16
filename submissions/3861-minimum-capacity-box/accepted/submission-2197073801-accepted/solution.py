class Solution:
    def minimumIndex(self, capacity: list[int], itemSize: int) -> int:
        res = (float('inf'), float('inf'))
        for i, n in enumerate(capacity):
            if n == itemSize:
                return i
            elif n > itemSize:
                res = min(res, (n, i))
        return res[1] if res != (float('inf'), float('inf')) else -1
