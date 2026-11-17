class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split(' ')
        n = len(words)
        if n == 1:
            return s
        count = 0
        res = [words[0]]
        vowels = {'a', 'e', 'i', 'o', 'u'}
        for c in words[0]:
            if c in vowels:
                count += 1
        
        for i in range(1, n):
            tmp = 0
            for c in words[i]:
                if c in vowels:
                    tmp += 1
            if tmp == count:
                res.append(words[i][::-1])
            else:
                res.append(words[i])

        return ' '.join(res)
