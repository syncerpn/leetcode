# union-find
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        p = [i for i in range(n)]
        r = [0 for _ in range(n)]
        c = [set([i]) for i in range(n)]
        def find(a):
            while a != p[a]:
                a = p[a]
            return a

        def union(a, b):
            pa = find(a)
            pb = find(b)
            if pa != pb:
                if r[pa] < r[pb]:
                    p[pa] = pb
                    r[pb] += 1
                    c[pb] |= c[pa]
                    c[pa] = set()
                else:
                    p[pb] = pa
                    r[pa] += 1
                    c[pa] |= c[pb]
                    c[pb] = set()

        for a, b in pairs:
            union(a, b)
        ans = [""] * n
        for i in range(n):
            ss = []
            c[i] = sorted(list(c[i]))
            for a in c[i]:
                ss.append(s[a])
            ss.sort()
            for i, a in enumerate(c[i]):
                ans[a] = ss[i]
        return "".join(ans)