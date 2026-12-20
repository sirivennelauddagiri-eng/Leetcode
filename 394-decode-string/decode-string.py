class Solution:
    def decodeString(self, s: str) -> str:
        num = 0
        curr = ""
        st = []
        for i in s:
            if i.isdigit():
                num = num*10 + int(i)
            elif i == '[':
                st.append((curr,num))
                curr = ""
                num = 0
            elif i == ']':
                prev,count = st.pop()
                curr = prev + curr * count
            else:
                curr += i
        return curr
