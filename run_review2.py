"""
Review-2 Runner Script

Runs:
1. Property Verifier Agent (semantic, adversarial testing)
2. Random Testing Baseline (crash-only testing)

Prints structured experimental results for comparison.
"""

import sys
import os

# Ensure project root is on Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.property_verifier import PropertyVerifierAgent
from baseline.random_tester import RandomTester

# Import LLM-generated target functions
from targets.llm_generated.average import average
from targets.llm_generated.palindrome import is_palindrome
from targets.llm_generated.buggy_sort import sort_array


def main():
    verifier = PropertyVerifierAgent(num_trials=50)
    baseline = RandomTester(num_trials=50)

    functions = [
        average,
        is_palindrome,
        sort_array,
    ]

    for func in functions:
        print("=" * 60)
        print(f"Running Property Verifier on: {func.__name__}")

        # -------- Property Verifier --------
        result = verifier.verify(func)

        print("Property Verifier Results:")
        print(f"  Category           : {result['category']}")
        print(f"  Tests run          : {result['tests_run']}")
        print(f"  Violations found   : {result['violations_found']}")
        print(f"  Silent bugs        : {result['silent_bugs']}")
        print(f"  Crashes            : {result['crashes']}")
        print(f"  Time taken (sec)   : {result['time_taken_sec']}")

        # ---- Violation Breakdown (IMPORTANT) ----
        violation_summary = {}
        for v in result["details"]:
            prop = v["property"]
            violation_summary[prop] = violation_summary.get(prop, 0) + 1

        if violation_summary:
            print("  Violation breakdown:")
            for prop, count in violation_summary.items():
                print(f"    - {prop}: {count}")
        else:
            print("  No semantic violations detected.")

        # -------- Random Testing Baseline --------
        baseline_result = baseline.run(func)

        print("\nBaseline (Random Testing) Results:")
        print(f"  Tests run        : {baseline_result['tests_run']}")
        print(f"  Crashes detected : {baseline_result['crashes']}")
        print(f"  Time taken (sec) : {baseline_result['time_taken_sec']}")

    print("=" * 60)
    print("Review-2 execution completed successfully.")


if __name__ == "__main__":
    main()
