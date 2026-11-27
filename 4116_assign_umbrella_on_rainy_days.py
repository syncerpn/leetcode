# easy
class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        a, b = 0, 0
        ans = []
        n = len(rain)
        for i, r in enumerate(rain):
            aa = False
            if r == 1 and i < n - 1:
                aa = r == rain[i+1]
            bb = r == 1
            if aa and bb:
                if b < a:
                    b += 1
                    ans.append("Bob")
                else:
                    a += 1
                    ans.append("Alice")
            elif aa:
                a += 1
                ans.append("Alice")
            elif bb:
                b += 1
                ans.append("Bob")
            else:
                ans.append("None")
        return ans