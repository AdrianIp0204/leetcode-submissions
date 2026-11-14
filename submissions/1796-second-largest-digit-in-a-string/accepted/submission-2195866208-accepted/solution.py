class Solution:
    def secondHighest(self, s: str) -> int:
        net = set()
        heap = []
        for c in s:
            if c.isnumeric() and c not in net:
                net.add(c)
                heappush(heap, -int(c))

        if len(net) < 2:
            return -1
        heappop(heap)
        return -heap[0]
