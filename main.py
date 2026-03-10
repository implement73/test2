s = '()'
def fun():
    stack = []
    pairs = {')':'(',']':'[','}':'{'}
    for char in s:
        if char in pairs.values():
            stack.append(char)
            continue
        if stack and pairs[char] == stack[-1]:
              stack.pop()
        else:
             return False
    return False if stack else True        
    

    