# not that hard
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m = {c: set([c]) for c in sub}
        for a, b in mappings:
            if a not in m:
                m[a] = set()
            m[a].add(b)

        def match(k):
            for i, c in enumerate(sub):
                if s[k+i] not in m[c]:
                    return False
            return True
        
        for k in range(len(s) - len(sub) + 1):
            if match(k):
                return True
        return False

# following solution is the real solution we should arrive at
# considering this is a hard problem
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        place = defaultdict(int)  # place[c]: where c stands in sub, as bits
        for j, c in enumerate(sub):
            place[c] |= 1 << j
        fits = place.copy()  # fits[ch]: the places of sub where ch is accepted
        for old, new in mappings:
            fits[new] |= place[old]

        state, last = 0, 1 << len(sub) - 1
        for ch in s:
            state = (state << 1 | 1) & fits[ch]  # bit j: the last j + 1 characters of s fit the first j + 1 of sub
            if state & last:
                return True
        return False