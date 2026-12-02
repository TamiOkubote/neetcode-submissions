class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = "+-*/"
        for token in tokens:
            if token in operators:
                last_number = stack.pop()
                previous_number = stack.pop()
                if token == "+":
                    calculation = int(previous_number + last_number)
                elif token == "*":
                    calculation = int(previous_number * last_number)
                elif token == "-":
                    calculation = int(previous_number - last_number)
                elif token == "/":
                    calculation = int(previous_number / last_number)
                stack.append(calculation)
            else:
                stack.append(int(token))
        return stack[-1]
        