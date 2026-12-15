class PrefixTree:

    def __init__(self):
        self.root = [dict(),False]

    def insert(self, word: str) -> None:
        pointer=self.root
        for char in word:
            if char not in pointer[0]:
                pointer[0][char]=[dict(),False]
            pointer = pointer[0][char]
        pointer[1]=True


    def search(self, word: str) -> bool:
        pointer = self.root
        for char in word:
            if char not in pointer[0]:
                return False
            pointer = pointer[0][char]
        if pointer[1]: return True
        else: return False


    def startsWith(self, prefix: str) -> bool:
        pointer = self.root
        for char in prefix:
            if char not in pointer[0]:
                return False
            pointer = pointer[0][char]
        return True
