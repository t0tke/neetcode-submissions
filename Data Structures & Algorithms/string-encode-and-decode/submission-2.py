from typing import List

class Solution:
    def encodeWord(self, s: str) -> str:
        ret = str()
        for x in s:
            ret += chr((ord(x) + 1) % 256)
        return ret

    def decodeWord(self, s: str) -> str:
        ret = str()
        for x in s:
            ret += chr((ord(x) - 1) % 256)
        return ret

    def encode(self, strs: List[str]) -> str:
        s = str()
        for i in range(len(strs)):
            s += self.encodeWord(strs[i])
            s += chr(257)
        return s

    def decode(self, s: str) -> List[str]:
        ret_list = s.split(chr(257))

        for index in range(len(ret_list)):
            ret_list[index] = self.decodeWord(ret_list[index])

        ret_list.pop()
        return ret_list