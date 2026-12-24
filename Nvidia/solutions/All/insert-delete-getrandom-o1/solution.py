"""
Insert Delete GetRandom O(1) (Medium).

LeetCode: https://leetcode.com/problems/insert-delete-getrandom-o1
"""

from __future__ import annotations


# ---------------------------------------------------------------------------
# Attempt A (me)
# ---------------------------------------------------------------------------
class RandomizedSet:

    def __init__(self):
        self.numMap = {}
        self.nums = []

    def insert(self, val: int) -> bool:
        if val not in self.numMap:
            self.numMap[val] = len(self.nums)
            self.nums.append(val)
            return True
        return False
        

    def remove(self, val: int) -> bool:
        if val not in self.numMap:
            return False
        curr = self.numMap[val]
        last = self.nums[-1]
        self.nums[curr] = last
        self.numMap[last] = curr
        self.nums.pop()
        del self.numMap[val]
        return True


    def getRandom(self) -> int:
        return random.choice(self.nums)
        



# ---------------------------------------------------------------------------
# Attempt B (colleague)
# ---------------------------------------------------------------------------
class RandomizedSetAttemptB:
    def __init__(self):
        """Initialize the RandomizedSet object."""
        # TODO: implement
        raise NotImplementedError

    def insert(self, val: int) -> bool:
        """Insert val if not present. Return True if inserted."""
        # TODO: implement
        raise NotImplementedError

    def remove(self, val: int) -> bool:
        """Remove val if present. Return True if removed."""
        # TODO: implement
        raise NotImplementedError

    def getRandom(self) -> int:
        """Return a random element from the current set."""
        # TODO: implement
        raise NotImplementedError


# Default export used by tests (switch when ready).
RandomizedSet = RandomizedSetAttemptA
