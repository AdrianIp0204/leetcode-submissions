class Solution:
    def arrangeWords(self, text: str) -> str:
        s = text.split(' ')
        s[0] = s[0].lower()
        s.sort(key=len)
        s[0] = s[0].capitalize()
        return ' '.join(s)
