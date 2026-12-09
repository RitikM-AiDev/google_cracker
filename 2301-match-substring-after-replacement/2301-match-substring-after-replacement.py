class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        def check(st):
            if st in s:
                return True
        f={}
        for i in mappings:
            f[i[0]] = f.get(i[0], []) + [i[-1]]
        if check(sub):
            return True
        st = []
        for i in range(len(s)-len(sub)+1):
            if s[i] == sub[0] or s[i] in f.get(sub[0], []):
                st.append(i)
        for sta in st:
            valid = True
            for j in range(len(sub)):
                if sub[j] != s[sta+j] and s[sta+j] not in f.get(sub[j], set()):
                    valid = False
                    break
            if valid:
                return True
        return False

        

        