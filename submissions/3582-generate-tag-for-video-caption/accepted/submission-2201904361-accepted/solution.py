class Solution:
    def generateTag(self, caption: str) -> str:
        i = 0
        n = len(caption)
        res = ['#']
        seen = False
        while i < n and len(res) < 100:
            if caption[i].isalpha():
                if not seen:
                    res.append(caption[i].lower())
                    seen = True
                else:
                    if i != 0:
                        if caption[i-1] == ' ':
                            res.append(caption[i].upper())
                        else:
                            res.append(caption[i].lower())
            i += 1
        return ''.join(res)
