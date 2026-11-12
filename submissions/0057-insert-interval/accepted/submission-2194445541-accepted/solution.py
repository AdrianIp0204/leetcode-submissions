class Solution:
    def insert(self, nums: list[list[int]], new: list[int]) -> list[list[int]]:
        res = []
        inserted = False
        for n in nums:
            if n[1] < new[0]:
                res.append(n)
            elif n[0] > new[1]:
                if not inserted:
                    res.append(new)
                    inserted = True
                res.append(n)
            else:
                new = [min(n[0], new[0]), max(n[1], new[1])]
        if not inserted:
            res.append(new)
        return res
