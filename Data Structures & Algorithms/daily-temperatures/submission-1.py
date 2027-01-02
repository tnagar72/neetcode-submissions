class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        stack = []
        result = [0] * len(temperatures)

        for idx, num in enumerate(temperatures):
            if not stack:
                stack.append((num, idx))
            else:
                if num > stack[-1][0]:
                    while stack[-1][0] < num:
                        popped = stack.pop()
                        result[popped[1]] = idx - popped[1]
                        if not stack:
                            break
                stack.append((num, idx))
        

        for num in stack:
            result[stack.pop()[1]] = 0


        return result




        