# Example 1:
# Input: s = "()"
# Output: true

# Example 2:
# Input: s = "()[]{}"
# Output: true

# Example 3:
# Input: s = "(]"
# Output: false

def validateParentheses(data):
    stack=list()
    for i in data:
        if i=='{' or i=='[' or i=='(':
            stack.append(i)
        else:
            if stack and ((i=='}' and stack[-1]=='{') or (i==']' and stack[-1]=='[') or (i==')' and stack[-1]=='(')):
                stack.pop()
            else:
                return False
    return len(stack)==0

print(validateParentheses("()")) # expected True
print(validateParentheses("()[]{}")) # expected True
print(validateParentheses("(]")) # expected False