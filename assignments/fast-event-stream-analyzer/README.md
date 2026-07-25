# 📘 Assignment: Fast Event Stream Analyzer (Sliding Window)

## 🎯 Objective

Practice algorithmic problem solving by comparing a brute-force solution with an optimized sliding-window solution, then apply the faster approach to analyze event streams efficiently.

## 📝 Tasks

### 🛠️ Build a Baseline Brute-Force Solution

#### Description
Write a function that finds the maximum sum of any contiguous window of size `k` using a straightforward nested-loop approach.

#### Requirements
Completed program should:

- Implement `max_sum_bruteforce(nums, k)`.
- Return the maximum window sum for valid input.
- Raise `ValueError` when `k <= 0` or `k > len(nums)`.

### 🛠️ Optimize with Sliding Window

#### Description
Write a second function that solves the same problem in linear time by reusing the previous window sum instead of recomputing each window.

#### Requirements
Completed program should:

- Implement `max_sum_sliding_window(nums, k)`.
- Produce the same output as the brute-force version.
- Run in O(n) time with O(1) extra space.

### 🛠️ Detect Alert Windows in a Stream

#### Description
Use the sliding-window pattern to find the first window whose average is greater than or equal to an alert threshold.

#### Requirements
Completed program should:

- Implement `first_alert_window(events, k, threshold)`.
- Return the starting index of the first matching window.
- Return `-1` if no window reaches the threshold.
