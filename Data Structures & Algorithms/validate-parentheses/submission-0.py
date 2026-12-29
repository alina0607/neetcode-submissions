class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dic = { ")":"(", "}":"{", "]":"[" }
                #key value

        for c in s:
            # c is key ).}.]
            if c in dic:
                if stack and stack[-1] == dic[c]:
                    stack.pop()
                else: return False

            else:
                stack.append(c)
        
        if not stack: return True
        else: return False