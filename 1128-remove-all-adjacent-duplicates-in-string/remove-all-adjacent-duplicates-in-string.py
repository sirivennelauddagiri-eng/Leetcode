class Solution:
    def removeDuplicates(self, s: str) -> str:
        st = []
        for i in s:
            st.append(i)
            if len(st)>=2 and st[-1] == st[-2]:
                st.pop()
                st.pop()
        return "".join(st)