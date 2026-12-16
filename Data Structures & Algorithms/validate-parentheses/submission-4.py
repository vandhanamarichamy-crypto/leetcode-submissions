class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        pairs = {
            ")":"(", 
            "]":"[", 
            "}":"{"
            }
        for i in s:
            if i in "({[":
                st.append(i)
            elif i in ")}]":
                if not st:
                    return False
                elif st[-1] == pairs[i]:
                    st.pop()
                else:
                    return False
        return len(st)==0
        
        