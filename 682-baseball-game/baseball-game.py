class Solution:
    def calPoints(self, operations: list[str]) -> int:
        st = []
        for i in operations:        
            if i == 'C':
                st.pop()
            elif i == 'D':
                st.append(st[-1]*2)
            elif i == '+':
                a = st[-1] + st[-2]
                st.append(a)
            else:
                st.append(int(i))

        return sum(st)