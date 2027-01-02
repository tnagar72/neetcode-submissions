class Solution:
    def isValid(self, s: str) -> bool:

        dictionary = {')': '(', '}': '{', ']': '['}

        stack = []

        for char in s:
            if char in dictionary:
                if not stack:
                    return False
                if stack.pop() == dictionary[char]:
                    continue
                else:
                    return False
            else:
                stack.append(char)
        
        if stack:
            return False
        return True


                
                
            
        