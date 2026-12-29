class Solution:
    def isPalindrome(self, s: str) -> bool:

        i = 0
        j = len(s) - 1

        while i < j:
            if not s[i].isalnum():
                i+=1
            if not s[j].isalnum():
                j-=1

            if s[j].isalnum() and s[i].isalnum():
                if s[j].casefold() == s[i].casefold():
                    i+=1
                    j-=1
                    continue
                else:
                    return False

        
        return True
        