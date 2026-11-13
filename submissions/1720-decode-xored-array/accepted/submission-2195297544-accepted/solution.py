class Solution:
    def decode(self, encoded: list[int], first: int) -> list[int]:
        res = [first]
        curr = first
        for n in encoded:
            curr ^= n
            res.append(curr)
        return res
