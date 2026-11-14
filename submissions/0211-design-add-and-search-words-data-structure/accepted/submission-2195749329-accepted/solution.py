class TrieNode:
    def __init__(self):
        self.childrien = {}
        self.end = False

class WordDictionary:

    def __init__(self):
        self.tree = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.tree
        for c in word:
            if c not in curr.childrien:
                curr.childrien[c] = TrieNode()
            curr = curr.childrien[c]
        curr.end = True


    def search(self, word: str) -> bool:        
        return self.dfs(self.tree, word)


    def dfs(self, node, word):
        if not word:
            return node.end

        if word[0] == '.':
            return any(self.dfs(node, word[1:]) for node in node.childrien.values())
        elif word[0] not in node.childrien:
            return False
        return self.dfs(node.childrien[word[0]], word[1:])
        


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)
