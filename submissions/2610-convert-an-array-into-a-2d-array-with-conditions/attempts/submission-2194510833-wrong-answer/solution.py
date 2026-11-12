class Solution:
    def findMatrix(self, nums: list[int]) -> list[list[int]]:
        res = []
        seen = set()
        tmp = []
        for n in nums:
            if n not in seen:
                tmp.append(n)
                seen.add(n)
            else:
                res.append(tmp)
                tmp = [n]
                seen = {n}
        res.append(tmp)
        return res
