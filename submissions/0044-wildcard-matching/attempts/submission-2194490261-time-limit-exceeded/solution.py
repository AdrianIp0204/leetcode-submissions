import re
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        tmp = []
        for c in p:
            if c == '?':
                tmp.append('[a-z]')
            elif c == '*':
                if not tmp or tmp[-1] != '[a-z]*':
                    tmp.append('[a-z]*')
            else:
                tmp.append(c)
        return bool(re.fullmatch(fr"{''.join(tmp)}", s))
