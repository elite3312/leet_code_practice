from utils.test_driver import test_driver_main
# import functools
# from utils.linked_list import print_list
# from itertools import combinations
# from collections import Counter
# from collections import deque
# import math
# import heapq
"""
1202. Smallest String With Swaps
Medium
Topics
premium lock icon
Companies
Hint
You are given a string s, and an array of pairs of indices in the string pairs where pairs[i] = [a, b] indicates 2 indices(0-indexed) of the string.

You can swap the characters at any pair of indices in the given pairs any number of times.

Return the lexicographically smallest string that s can be changed to after using the swaps.
"""
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))
        size = [1] * len(s)

        # find gives the root of a index in its group
        def find(index: int) -> int:
            if parent[index] != index:
                parent[index] = find(parent[index])
            return parent[index]

        def union(left: int, right: int) -> None:
            left_root = find(left)
            right_root = find(right)
            if left_root == right_root:
                return

            # if left group is smaller, swap left and right group
            # so that left group is alwasys bigger
            # merge right group into left group
            if size[left_root] < size[right_root]:
                left_root, right_root = right_root, left_root
            parent[right_root] = left_root
            size[left_root] += size[right_root]

        for left, right in pairs:
            union(left, right)

        # components is a dictionary that groups indices that can reach each other through swaps.
        """
        For s = "dcab" and pairs = [[0, 3], [1, 2]], the code builds:
        components = {
        0: [0, 3],
        1: [1, 2],
        }
        """
        components: dict[int, list[int]] = {}
        for index in range(len(s)):
            root = find(index)
            # creates an empty list the first time it sees a root,
            #  then adds the current index to that root’s list.
            # 0 has root 0, so it goes to 0
            # 1 has root 1, so it goes to 1
            # 2 has root 1, so it goes to 1
            # 3 has root 0, so it goes to 0
            components.setdefault(root, []).append(index)

        result = list(s)
        for indices in components.values():
            characters = sorted(s[index] for index in indices)#sort value in components, which is a list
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
