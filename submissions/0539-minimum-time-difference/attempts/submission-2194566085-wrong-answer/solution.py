from heapq import nlargest, nsmallest
class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        heap = []
        
        for t in timePoints:
            hh, mm = t.split(':')
            n = int(hh) * 60 + int(mm)
            heappush(heap, n)
            heappush(heap, 1440 - n)
        
        a, b = nsmallest(2, heap)
        return b-a
