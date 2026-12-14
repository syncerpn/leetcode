# union-find with restriction set checking
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        p = list(range(n))
        q = [0] * n
        s = [set([i]) for i in range(n)]
        r = [set() for _ in range(n)]

        def find(x):
            while x != p[x]:
                x = p[x]
            return x
        
        def union(x, y):
            px = find(x)
            py = find(y)
            if px == py:
                return True
            if px in s[py] or py in s[px]:
                return False

            for xx in r[px]:
                if xx in s[py]:
                    return False
            
            for yy in r[py]:
                if yy in s[px]:
                    return False

            if q[px] > q[py]:
                p[py] = px
                q[px] += 1
                s[px] |= s[py]
                r[px] |= r[py]
                r[py] = set()
                s[py] = set()
            else:
                p[px] = py
                q[py] += 1
                s[py] |= s[px]
                r[py] |= r[px]
                r[px] = set()
                s[px] = set()
            return True
        
        for x, y in restrictions:
            r[x].add(y)
            r[y].add(x)

        ans = []
        for x, y in requests:
            ans.append(union(x, y))
        
        return ans