# easy
class Solution:
    def decryptMessage(self, s: str) -> str:
        A = "abcdefghijklmnopqrstuvwxyz"
        ans = []
        s = s.split(" ")
        for si in s:
            ss, k = si.split("#")
            k = int(k)
            sss = []
            for c in ss:
                sss.append(A[(A.index(c) - k) % len(A)])
            sss = "".join(sss)
            ans.append(sss)
        return " ".join(ans)