"""
Semantic correctness definitions for LLM-generated code.

This file defines:
1. Function categories
2. Correctness properties (invariants)
3. Mapping between categories and properties

This file contains NO execution logic.
"""

from typing import Callable, List, Any
import random


# -----------------------------
# Function Categories
# -----------------------------

class FunctionCategory:
    NUMERIC_AGGREGATION = "numeric_aggregation"
    SEQUENCE_TRANSFORMATION = "sequence_transformation"
    PREDICATE = "predicate"


# -----------------------------
# Numeric Aggregation Properties
# -----------------------------

def property_range_preservation(func: Callable, nums: List[float]) -> bool:
    """
    For aggregation functions like average:
    min(nums) <= func(nums) <= max(nums)
    """
    if not nums:
        return True

    result = func(nums)
    return min(nums) <= result <= max(nums)


def property_order_invariance(func: Callable, nums: List[float]) -> bool:
    """
    Order of inputs should not affect the result.
    """
    shuffled = nums[:]
    random.shuffle(shuffled)
    return func(nums) == func(shuffled)


# -----------------------------
# Sequence Transformation Properties
# -----------------------------

def property_length_preservation(func: Callable, seq: List[Any]) -> bool:
    """
    Transformations like sort should preserve length.
    """
    return len(func(seq)) == len(seq)


def property_idempotence(func: Callable, seq: List[Any]) -> bool:
    """
    f(f(x)) == f(x)
    """
    return func(func(seq)) == func(seq)


def property_sorted_output(func: Callable, seq: List[Any]) -> bool:
    """
    Output must be sorted.
    """
    result = func(seq)
    return result == sorted(result)


# -----------------------------
# Predicate Properties
# -----------------------------

def property_symmetry(func: Callable, s: str) -> bool:
    """
    Palindrome-like predicates should be symmetric.
    """
    return func(s) == func(s[::-1])


# -----------------------------
# Property Registry
# -----------------------------

PROPERTY_REGISTRY = {
    FunctionCategory.NUMERIC_AGGREGATION: [
        property_range_preservation,
        property_order_invariance,
    ],
    FunctionCategory.SEQUENCE_TRANSFORMATION: [
        property_length_preservation,
        property_idempotence,
        property_sorted_output,
    ],
    FunctionCategory.PREDICATE: [
        property_symmetry,
    ],
}
