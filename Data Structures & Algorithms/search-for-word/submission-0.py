import heapq
from copy import deepcopy
from optparse import Option
from typing import Optional
from collections import deque
import math


class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        n = len(board)
        m = len(board[0])

        if len(word) > n * m:
            return False

        def dfs(i, j, k):
            if k == len(word):
                return True

            if i < 0 or i >= n or j < 0 or j >= m:
                return False

            if board[i][j] != word[k]:
                return False

            temp = board[i][j]
            board[i][j] = "#"

            ret = (
                dfs(i, j + 1, k + 1) or
                dfs(i + 1, j, k + 1) or
                dfs(i, j - 1, k + 1) or
                dfs(i - 1, j, k + 1)
            )

            board[i][j] = temp

            return ret

        for i in range(n):
            for j in range(m):
                if dfs(i, j, 0):
                    return True

        return False











