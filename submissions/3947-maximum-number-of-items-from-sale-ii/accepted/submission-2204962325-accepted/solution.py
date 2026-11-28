class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        factors, prices = zip(*items)
        have = [0] * (len(items) + 1)

        for factor in factors:
            have[factor] += 1
        
        @cache
        def deal(x):
            return sum(have[x::x]) - 1

        cheapest = min(prices)
        heap = []
        for factor, price in items:
            if price < 2 * cheapest:
                heappush(heap, (price, factor))

        copies = 0
        while heap and heap[0][0] <= budget:
            price, factor = heappop(heap)
            pairs = min(deal(factor), budget // price)
            copies += 2 * pairs
            budget -= pairs * price
        return copies + budget // cheapest
