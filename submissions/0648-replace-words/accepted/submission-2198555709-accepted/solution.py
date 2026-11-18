class TrieNode:
    def __init__(self):
        self.childrien = {}
        self.end = False

class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        head = TrieNode()
        for w in dictionary:
            curr = head
            for c in w:
                if c not in curr.childrien:
                    curr.childrien[c] = TrieNode()
                curr = curr.childrien[c]
            curr.end = True
        res = []
        sentence = sentence.split(' ')

        for word in sentence:
            curr = head
            for i, c in enumerate(word):
                if c not in curr.childrien:
                    res.append(word)
                    break
                curr = curr.childrien[c]
                if curr.end:
                    res.append(word[:i+1])
                    break
            else:
                res.append(word)

        return ' '.join(res)
