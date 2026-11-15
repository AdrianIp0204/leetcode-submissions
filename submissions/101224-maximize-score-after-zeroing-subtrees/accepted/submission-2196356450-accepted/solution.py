class Solution:
    def maxScore(self, parent: list[int], op: list[int], score: list[int]) -> int:
        parents = defaultdict(set)
        n = len(parent)
        for i in range(1, n):
            parents[parent[i]].add(i)

        def search(i):
            if i not in parents:
                return score[i]
            MIN = float('inf')
            SUM = 0
            for j in parents[i]:
                curr = search(j)
                MIN = min(MIN, curr)
                SUM += curr

            if op[i] == 0:
                if MIN < 0:
                    return score[i] + SUM - MIN
                else:
                    return score[i] + SUM 
            else:
                return score[i] + SUM - MIN
                
        return search(0)
