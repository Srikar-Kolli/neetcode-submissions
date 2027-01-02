class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in tokens:
            if i == "+":
                result = stack.pop() + stack.pop()
                stack.append(result)

            elif i == "-":
                num2 = stack.pop()
                num1 = stack.pop()
                result = num1 - num2
                stack.append(result)
            

            elif i == "*":
                result = stack.pop() * stack.pop()
                stack.append(result)
            
            elif i == "/":
                num2 = stack.pop()
                num1 = stack.pop()
                result = num1 / num2
                stack.append(int(result))
            
            else:
                stack.append(int(i))
        
        return stack[-1]




        
        