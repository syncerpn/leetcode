# just make the change then traverse
class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)
        g = {i: [] for i in range(n)}
        for c, p in enumerate(parent):
            if p == -1:
                continue
            
            g[p].append(c)
        
        A = set(s)
        d = {a: [] for a in A}
        def reroot(p):
            a = s[p]
            if d[a]:
                parent[p] = d[a][-1]
            d[a].append(p)
            for c in g[p]:
                reroot(c)
            d[a].pop()

        reroot(0)
        g = {i: [] for i in range(n)}
        for c, p in enumerate(parent):
            if p == -1:
                continue
            
            g[p].append(c)

        dp = [1] * n
        def treesize(p):
            for c in g[p]:
                dp[p] += treesize(c)
            return dp[p]
        treesize(0)

        return dp