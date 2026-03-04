"""
Property Verifier Agent

This agent checks semantic correctness of LLM-generated functions
using property-based verification.
"""

from typing import Callable, Dict, List
import random
import time

from agents.property_definitions import (
    FunctionCategory,
    PROPERTY_REGISTRY,
)


class PropertyVerifierAgent:
    def __init__(self, num_trials: int = 100):
        self.num_trials = num_trials
        self.results = {}

    # -----------------------------
    # Step 1: Detect Function Category
    # -----------------------------
    def detect_category(self, func_name: str) -> str:
        """
        Simple heuristic-based categorization.
        This can be improved later.
        """
        name = func_name.lower()

        if "avg" in name or "mean" in name:
            return FunctionCategory.NUMERIC_AGGREGATION
        if "sort" in name or "reverse" in name:
            return FunctionCategory.SEQUENCE_TRANSFORMATION
        if "palindrome" in name or "is_" in name:
            return FunctionCategory.PREDICATE

        # Default fallback
        return FunctionCategory.SEQUENCE_TRANSFORMATION

    # -----------------------------
    # Step 2: Generate Inputs
    # -----------------------------
    def generate_inputs(self, category: str):
        """
        Generate valid random inputs based on function category.
        """
        if category == FunctionCategory.NUMERIC_AGGREGATION:
            size = random.randint(1, 10)
            return [random.randint(-50, 50) for _ in range(size)]

        if category == FunctionCategory.SEQUENCE_TRANSFORMATION:
            size = random.randint(0, 10)
            return [random.randint(-100, 100) for _ in range(size)]

        if category == FunctionCategory.PREDICATE:
            length = random.randint(0, 10)
            letters = "abccbaXYZ"
            return "".join(random.choice(letters) for _ in range(length))

        return None

    # -----------------------------
    # Step 3: Verify Properties
    # -----------------------------
    def verify(self, func: Callable) -> Dict:
        """
        Main verification loop.
        """
        category = self.detect_category(func.__name__)
        properties = PROPERTY_REGISTRY[category]

        violations = []
        crashes = 0
        start_time = time.time()

        for _ in range(self.num_trials):
            test_input = self.generate_inputs(category)

            for prop in properties:
                try:
                    passed = prop(func, test_input)
                    if not passed:
                        violations.append({
                            "property": prop.__name__,
                            "input": test_input,
                            "type": "silent_bug"
                        })
                except Exception as e:
                    crashes += 1
                    violations.append({
                        "property": prop.__name__,
                        "input": test_input,
                        "type": "crash",
                        "error": str(e)
                    })

        end_time = time.time()

        self.results = {
            "function": func.__name__,
            "category": category,
            "tests_run": self.num_trials * len(properties),
            "violations_found": len(violations),
            "crashes": crashes,
            "silent_bugs": len([v for v in violations if v["type"] == "silent_bug"]),
            "time_taken_sec": round(end_time - start_time, 3),
            "details": violations,
        }

        return self.results
