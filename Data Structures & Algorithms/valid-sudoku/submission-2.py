class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # rows

        for row in board:
            hashset = set()
            for num in row:
                if num == '.':
                    continue
                elif int(num) >=1 or int(num)<=9:
                    if int(num) in hashset:
                        return False
                    else:
                        hashset.add(int(num))
                else:
                    return False
        
        # col


        for idx in range(9):
            hashset = set()
            for row in board:
                num = row[idx]
                if num == '.':
                    continue
                elif int(num) >=1 or int(num)<=9:
                    if int(num) in hashset:
                        return False
                    else:
                        hashset.add(int(num))
                else:
                    return False

        # squares
        
        horizontal_square = 0
        vertical_square = 0
        for vertical_index1 in range(3):
            for horizontal_index1 in range(3):
                hashset = set()
                for horizontal_index in range(3):
                    for vertical_index in range(3):
                        num = board[3*vertical_index1 + vertical_index][horizontal_index1*3 + horizontal_index]
                        if num == '.':
                            continue
                        elif int(num) >=1 and int(num)<=9:
                            if int(num) in hashset:
                                return False
                            else:
                                hashset.add(int(num))
                        else:
                            return False

        return True







        