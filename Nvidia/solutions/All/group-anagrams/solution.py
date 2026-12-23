"""
Group Anagrams (Medium).

LeetCode: https://leetcode.com/problems/group-anagrams
"""

from __future__ import annotations
from collections import defaultdict

# ---------------------------------------------------------------------------
# Attempt A (me)
# ---------------------------------------------------------------------------
def group_anagrams_attempt_a(strs: list[str]) -> list[list[str]]:
    """Solve Group Anagrams (Attempt A)."""
    groups = defaultdict(list)
    for s in strs:
       key = "".join(sorted(s))
       groups[key].append(s)

    return list(groups.values())


# ---------------------------------------------------------------------------
# Attempt B (colleague)
# ---------------------------------------------------------------------------
def group_anagrams_attempt_b(strs: list[str]) -> list[list[str]]:
    """Solve Group Anagrams (Attempt B)."""
    # TODO: implement
    raise NotImplementedError


# Default export used by tests (switch when ready).
solve = group_anagrams_attempt_a
