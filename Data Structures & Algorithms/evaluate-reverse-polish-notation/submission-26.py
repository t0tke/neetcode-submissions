class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {"+", "-", "*", "/"}

        for x in tokens:
            if x in operators:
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

        return stack.pop()