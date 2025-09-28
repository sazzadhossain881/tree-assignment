class TreeNode:
    def __init__(self, hash, left=None, right=None):
        self.hash = hash
        self.left = left
        self.right = right

def findTrueAncestor(root, hashA, hashB):

    def findPaths(node, target_hash, path, paths):
        if node is None:
            return
        path.append(node)
        if node.hash == target_hash:
            paths.append(list(path))
        findPaths(node.left, target_hash, path, paths)
        findPaths(node.right, target_hash, path, paths)
        path.pop()

    pathsA, pathsB = [], []
    findPaths(root, hashA, [], pathsA)
    findPaths(root, hashB, [], pathsB)

    if not pathsA or not pathsB:
        return None

    max_depth = -1
    lca_candidate = None

    for pathA in pathsA:
        for pathB in pathsB:
            min_len = min(len(pathA), len(pathB))
            i = 0
            while i < min_len and pathA[i] is pathB[i]:
                i += 1
            if i-1 > max_depth:
                max_depth = i-1
                lca_candidate = pathA[i-1] if i > 0 else None

    return lca_candidate


if __name__ == "__main__":

    root = TreeNode("0x1A3",
        left=TreeNode("0x2B7", 
            left=TreeNode("0x4C1"),
            right=TreeNode("0x5D9")
        ),
        right=TreeNode("0x2B7",
            left=TreeNode("0x4C1"),
            right=TreeNode("0x6E3")
        )
    )

    a = findTrueAncestor(root, "0x4C1", "0x5D9")
    print("Case 1:", a.hash if a else None)

    b = findTrueAncestor(root, "0x4C1", "0x4C1")
    print("Case 2:", b.hash if b else None)

    root.right.right = None
    c = findTrueAncestor(root, "0x5D9", "0x6E3")
    print("Case 3:", c.hash if c else None)

    root.right.right = TreeNode("0x6E3")
    d = findTrueAncestor(root, "0x5D9", "0x6E3")
    print("Case 4:", d.hash if d else None)

    e = findTrueAncestor(root, "0xXYZ", "0x5D9")
    print("Case 5:", e.hash if e else None)
