class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # putting each character of the first word in the dict

        if len(t) != len(s):
            return False

        ct_char = {}

        for char in s:
            if char in ct_char:
                ct_char[char] += 1
            else:
                ct_char[char] = 1

        ## now checking against the other word

        for char in t:
            if char in ct_char:
                ct_char[char] -= 1
            else:
                return False


        for key, value in ct_char.items():
            if value != 0:
                return False

        return True        