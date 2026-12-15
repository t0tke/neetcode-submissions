class WordDictionary:

    def __init__(self):
        self.root = [dict(), False]

    def addWord(self, word: str) -> None:
        pointer = self.root
        for char in word:
            if char not in pointer[0]:
                pointer[0][char] = [dict(), False]
            pointer = pointer[0][char]
        pointer[1] = True

    def search(self, word: str) -> bool:

        def find(pointer, k):
            if k == len(word):
                if pointer[1]: return True
                else: return False

            if word[k] == '.':
                for lst in pointer[0]:
                    if find(pointer[0][lst], k + 1): return True
            else:
                if word[k] in pointer[0]:
                    if find(pointer[0][word[k]], k + 1): return True

            return False

        return find(self.root, 0)