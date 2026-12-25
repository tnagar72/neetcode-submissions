class Solution:

    def encode(self, strs: List[str]) -> str:
        retrun = ""
        for str1 in strs:
            retrun += str(len(str1)) + '#' +  str1
        print(retrun)

        return retrun
    def decode(self, s: str) -> List[str]:
        retrun1 = []

        while len(s) != 0:
            index_of_hash_is = s.find('#')
            # print(index_of_hash_is)
            num_chats_to_parse = int(s[:index_of_hash_is])
            s = s[index_of_hash_is + 1:]
            retrun1.append(s[:num_chats_to_parse])
            # print(retrun1)
            s = s[num_chats_to_parse:]

        return retrun1




