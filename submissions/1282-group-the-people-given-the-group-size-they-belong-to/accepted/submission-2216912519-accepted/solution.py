from collections import defaultdict
class Solution:
    def groupThePeople(self, groupSizes: list[int]) -> list[list[int]]:
        wap = defaultdict(list)
        res = []
        for i, n in enumerate(groupSizes):
            wap[n].append(i)
            if len(wap[n]) == n:
                res.append(wap[n])
                wap[n] = []
        return res
