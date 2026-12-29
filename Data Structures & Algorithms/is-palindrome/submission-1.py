class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        ct = 0



        # counting total number of characters
        for char in s:
            if char.isalnum():
                ct+=1
        if ct == 0 or ct == 1:
            return True

        print("count: " + str(ct))

        i = 0

        if ct % 2 == 1:
            num_characters_traverse = (ct - 1)/2
            j = int(((ct + 1)/2) + 1)
        else:
            num_characters_traverse = ct / 2
            j = int((ct/2) + 1)

        print("j: " + str(j))

        ## finding this index:
        
        ct2 = 0

        for idx, char in enumerate(s):
            if char.isalnum():
                j = idx

        print("j: " + str(j))
        loop_var = 0
        
        while loop_var <= num_characters_traverse:
            while True:
                if not s[i].isalnum():
                    i+=1
                if not s[j].isalnum():
                    j-=1
                
                if s[i].isalnum() and s[j].isalnum():
                    print("s[i]: " + str(s[i]))
                    print("s[j]: " + str(s[j]))
                    if s[i].casefold() == s[j].casefold():
                        loop_var += 1
                        i +=1
                        j -= 1
                        break
                    else:
                        return False
        

        return True

            

            
            
            
            

        