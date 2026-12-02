from utils.test_driver import test_driver_main
# import functools
# from utils.linked_list import print_list
# from itertools import combinations
# from collections import Counter
# from collections import deque
# import math
# import heapq
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))
        size = [1] * len(s)

        def find(index: int) -> int:
            if parent[index] != index:
                parent[index] = find(parent[index])
            return parent[index]

        def union(left: int, right: int) -> None:
            left_root = find(left)
            right_root = find(right)
            if left_root == right_root:
                return

            if size[left_root] < size[right_root]:
                left_root, right_root = right_root, left_root
            parent[right_root] = left_root
            size[left_root] += size[right_root]

        for left, right in pairs:
            union(left, right)

        components: dict[int, list[int]] = {}
        for index in range(len(s)):
            root = find(index)
            components.setdefault(root, []).append(index)

        result = list(s)
        for indices in components.values():
            characters = sorted(s[index] for index in indices)
            for index, character in zip(indices, characters):
                result[index] = character

        return "".join(result)

if __name__ == "__main__":
    sol = Solution()

    index = 0

    tests = [
        [["cba",[[0,1],[1,2]]],"abc"],
        [["dcab",[[0,3],[1,2]]],"bacd"],
        [["dcab",[[0,3],[1,2],[0,2]]],"abcd"],
    ]

    test_driver_main(sol.smallestStringWithSwaps   , tests, index)
