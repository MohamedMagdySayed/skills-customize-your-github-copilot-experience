from typing import List


def max_sum_bruteforce(nums: List[int], k: int) -> int:
    """Return the maximum sum of any contiguous window of size k.

    TODO:
    - Validate k
    - Use a nested-loop brute-force approach
    """
    raise NotImplementedError


def max_sum_sliding_window(nums: List[int], k: int) -> int:
    """Return the maximum sum of any contiguous window of size k.

    TODO:
    - Validate k
    - Compute first window sum
    - Slide one step at a time by removing left value and adding right value
    - Track and return max sum
    """
    raise NotImplementedError


def first_alert_window(events: List[int], k: int, threshold: float) -> int:
    """Return the first start index where window average >= threshold, else -1.

    TODO:
    - Validate k
    - Use a sliding window sum
    - Check each window average against threshold
    """
    raise NotImplementedError


if __name__ == "__main__":
    sample = [4, 1, 3, 5, 2, 8, 1, 6]
    k = 3

    # Uncomment after implementation:
    # print(max_sum_bruteforce(sample, k))
    # print(max_sum_sliding_window(sample, k))
    # print(first_alert_window(sample, k, threshold=5.0))
