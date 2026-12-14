from collections import defaultdict
class Solution:
    def subdomainVisits(self, cpdomains: list[str]) -> list[str]:
        nap = defaultdict(int)
        for visit in cpdomains:
            visit = visit.split(' ')
            count = int(visit[0])
            domains = visit[1].split('.')
            if len(domains) == 2:
                a, b = domains
                nap[b] += count
                nap[f'{a}.{b}'] += count
            else:
                a, b, c = domains
                nap[c] += count
                nap[f'{b}.{c}'] += count
                nap[f'{a}.{b}.{c}'] += count
        res = []
        for k, v in nap.items():
            res.append(f'{v} {k}')
        return res
