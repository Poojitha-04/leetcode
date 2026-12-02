class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX, rootY = find(x), find(y)
            if rootX != rootY:
                parent[rootX] = rootY

        # 1. Connect all swappable indices
        for i, j in pairs:
            union(i, j)

        # 2. Group indices by their connected component root
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        # 3. Sort characters within each component and rebuild the string
        res = list(s)
        for indices in groups.values():
            chars = sorted(res[i] for i in indices)
            for idx, char in zip(indices, chars):
                res[idx] = char

        return "".join(res)
