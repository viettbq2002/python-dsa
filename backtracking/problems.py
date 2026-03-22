from typing import List


class BackTrackingProblems:
    def __init__(self):
        pass

    def permute(self, nums):
        pass

    def subsets(self, nums: List[int]) -> List[List[int]]:
        res, sol = [], []  # res will store the final list of subsets
        # sol is the current subset being built
        n = len(nums)  # n is the length of nums

        def backtrack(i):
            if i == n:  # Base case: if we've considered all elements
                res.append(sol[:])  # Add a copy of the current subset to result
                return
            # Case 1: Don't include nums[i]
            backtrack(i + 1)
            # Case 2: Include nums[i]
            sol.append(nums[i])
            backtrack(i + 1)
            sol.pop()  # Backtrack (remove last element to explore other paths)

        backtrack(0)  # Start recursion from index 0
        return res
