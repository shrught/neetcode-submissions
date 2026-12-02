class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if len(temperatures) == 1:
            return [0]
    
        stk = deque()
        count = 0

        res = [0] * len(temperatures)
        for i in range(len(temperatures)):
            while stk and temperatures[stk[-1]] < temperatures[i]:
                prevIndex = stk.pop()
                res[prevIndex] = i - prevIndex

            stk.append(i)
            

        return res