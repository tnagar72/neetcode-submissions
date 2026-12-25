class Solution:

    def encode(self, strs: List[str]) -> str:
        retrun = ""
        for str1 in strs:
            retrun += str(len(str1)) + '#' +  str1
        print(retrun)

        return retrun
    def decode(self, s: str) -> List[str]:
        retrun1 = []

        pointer = 0

        while pointer < len(s):
            index_of_hash_is = s.find('#', pointer)
            # print(index_of_hash_is)
            num_chats_to_parse = int(s[pointer:index_of_hash_is])
            # s = s[index_of_hash_is + 1:]
            pointer = index_of_hash_is + 1
            retrun1.append(s[pointer:num_chats_to_parse + pointer])
            # print(retrun1)
            pointer = pointer + num_chats_to_parse
            # s = s[num_chats_to_parse:]

        return retrun1




