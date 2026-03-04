"""
Random Testing Baseline

Generates random inputs and checks only for crashes.
Used for comparison with Property Verifier.
"""

import random
import time
from typing import Callable, Dict


class RandomTester:
    def __init__(self, num_trials: int = 50):
        self.num_trials = num_trials

    def generate_input(self, func_name: str):
        name = func_name.lower()

        if "avg" in name or "mean" in name or "average" in name:
            size = random.randint(0, 10)
            return [random.randint(-50, 50) for _ in range(size)]

        if "sort" in name:
            size = random.randint(0, 10)
            return [random.randint(-100, 100) for _ in range(size)]

        if "palindrome" in name:
            length = random.randint(0, 10)
            letters = "abcXYZ"
            return "".join(random.choice(letters) for _ in range(length))

        return None

    def run(self, func: Callable) -> Dict:
        crashes = 0
        start_time = time.time()

        for _ in range(self.num_trials):
            inp = self.generate_input(func.__name__)
            try:
                func(inp)
            except Exception:
                crashes += 1

        end_time = time.time()

        return {
            "function": func.__name__,
            "tests_run": self.num_trials,
            "crashes": crashes,
            "time_taken_sec": round(end_time - start_time, 3),
        }
