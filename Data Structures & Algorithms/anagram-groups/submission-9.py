class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagram_dict = dict()

        def createsCtArray(str1) -> List[int]:
            new_array = [0] * 26
            for char in str1:
                new_array[ord(char) - ord('a')] += 1
            

            return new_array
        
        for each_str in strs:
            str_tup = tuple(createsCtArray(each_str))
            if str_tup in anagram_dict:
                anagram_dict[str_tup].append(each_str)
            else:
                anagram_dict[str_tup] = []
                anagram_dict[str_tup].append(each_str)
                
        
        return list(anagram_dict.values()) 

        