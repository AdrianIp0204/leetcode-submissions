class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        tmp = []
        
        for t in timePoints:
            hh, mm = t.split(':')
            tmp.append(int(hh) * 60 + int(mm))
        tmp.sort()
        res = float('inf')
        for i in range(1, len(tmp)):
            res = min(res, tmp[i] - tmp[i-1])
        return min(res, 1440 + tmp[0] - tmp[-1])
