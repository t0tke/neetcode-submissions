class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for x in tokens:
            if not x.isdigit() and not x.removeprefix('-').isdigit():
                r2 = stack.pop()
                r1 = stack.pop()
                if x == '+':
                    stack.append(r1 + r2)
                elif x == '-':
                    stack.append(r1 - r2)
                elif x == '*':
                    stack.append(r1 * r2)
                else:
                    stack.append(int(r1 / r2))
            else:
                stack.append(int(x))
        return int(stack.pop())