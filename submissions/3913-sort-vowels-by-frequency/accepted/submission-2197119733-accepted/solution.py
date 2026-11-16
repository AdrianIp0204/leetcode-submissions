from collections import OrderedDict
class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = {'a', 'e', 'i', 'o', 'u'}
        wap = OrderedDict()
        for c in s:
            if c in vowels:
                wap[c] = wap.get(c, 0) + 1
        
        res = []
        
        curr_max = max(wap.values(),default=0)
        curr = ''
        for k, v in wap.items():
            if v == curr_max:
                curr = k
                break
        count = 0

        for c in s:
            if c in vowels:
                res.append(curr)
                count += 1
                if count == curr_max:
                    del wap[curr]
                    count = 0
                    curr_max = max(wap.values(), default=0)
                    for k, v in wap.items():
                        if v == curr_max:
                            curr = k
                            break
            else:
                res.append(c)
        return ''.join(res)
