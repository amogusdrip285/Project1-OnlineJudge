"""Unit tests for F11 plagiarism detection (tokenizer + k-gram winnowing)."""

from judge.plagiarism import (
    SubmissionSnippet,
    compute_similarity,
    find_plagiarism_pairs,
    fingerprint,
    tokenize,
)

CPP_ORIGINAL = """
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<long long> arr(n);
    long long total = 0;
    for (int i = 0; i < n; i++) {
        cin >> arr[i];
        if (arr[i] > 0) {
            total += arr[i] * 2;
        } else {
            total -= arr[i];
        }
    }
    cout << total << "\\n";
    return 0;
}
"""

CPP_COPIED_RENAMED = """
#include <bits/stdc++.h>
using namespace std;
// Totally my own original work!
int main() {
    int count;
    cin >> count;
    vector<long long> nums(count);
    long long answer = 0;
    /* loop over elements */
    for (int idx = 0; idx < count; idx++) {
        cin >> nums[idx];
        if (nums[idx] > 0) {
            answer += nums[idx] * 3;
        } else {
            answer -= nums[idx];
        }
    }
    cout << answer << "\\n";
    return 0;
}
"""

CPP_UNRELATED = """
#include <iostream>
#include <map>
#include <string>

long long solve_recursive(int left, int right) {
    if (left >= right) return 1;
    int mid = (left + right) / 2;
    return solve_recursive(left, mid) + solve_recursive(mid + 1, right);
}

int main() {
    std::map<std::string, int> freq;
    std::string word;
    while (std::cin >> word) {
        freq[word] = freq[word] + 1;
    }
    std::cout << solve_recursive(0, (int)freq.size()) << std::endl;
}
"""

PY_ORIGINAL = """
import sys

def compute_score(values):
    best = 0
    current = 0
    for item in values:
        if item % 2 == 0:
            current += item
        else:
            current = max(0, current - item)
        if current > best:
            best = current
    return best

data = list(map(int, sys.stdin.read().split()))
print(compute_score(data[1:]))
"""

PY_COPIED_RENAMED = """
import sys

# renamed variables and added docstring
def helper_fn(nums):
    \"\"\"Calculate result.\"\"\"
    ans = 0
    cur = 0
    for x in nums:
        if x % 2 == 0:
            cur += x
        else:
            cur = max(0, cur - x)
        if cur > ans:
            ans = cur
    return ans

raw = list(map(int, sys.stdin.read().split()))
print(helper_fn(raw[1:]))
"""

PY_UNRELATED = """
from collections import deque

def bfs(graph, start):
    seen = {start}
    q = deque([start])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph.get(u, ()):
            if v not in seen:
                seen.add(v)
                q.append(v)
    return order

print(len(bfs({1: [2, 3], 2: [4]}, 1)))
"""


def test_cpp_renamed_variables_get_high_similarity():
    """FEATURES §5: two copied solutions with renamed variables get >= 0.8 similarity."""
    pairs = find_plagiarism_pairs(
        [
            SubmissionSnippet(10, 1, "cpp17", CPP_ORIGINAL),
            SubmissionSnippet(20, 2, "cpp17", CPP_COPIED_RENAMED),
            SubmissionSnippet(30, 3, "cpp17", CPP_UNRELATED),
        ],
        min_similarity=0.5,
    )
    assert len(pairs) == 1
    assert pairs[0].submission_a == 10
    assert pairs[0].submission_b == 20
    assert pairs[0].similarity >= 0.8


def test_python_renamed_variables_get_high_similarity():
    pairs = find_plagiarism_pairs(
        [
            SubmissionSnippet(101, 1, "python3", PY_ORIGINAL),
            SubmissionSnippet(102, 2, "python3", PY_COPIED_RENAMED),
            SubmissionSnippet(103, 3, "python3", PY_UNRELATED),
        ],
        min_similarity=0.5,
    )
    assert len(pairs) == 1
    assert (pairs[0].submission_a, pairs[0].submission_b) == (101, 102)
    assert pairs[0].similarity >= 0.8


def test_java_renamed_variables_get_high_similarity():
    java_a = """
    import java.util.Scanner;
    public class Main {
        public static void main(String[] args) {
            Scanner sc = new Scanner(System.in);
            int n = sc.nextInt();
            long sum = 0;
            for (int i = 0; i < n; i++) {
                long x = sc.nextLong();
                if (x > 0) sum += x;
            }
            System.out.println(sum);
        }
    }
    """
    java_b = """
    import java.util.*;
    public class Main {
        // renamed identifiers
        public static void main(String[] argv) {
            Scanner reader = new Scanner(System.in);
            int m = reader.nextInt();
            long total = 0;
            for (int k = 0; k < m; k++) {
                long val = reader.nextLong();
                if (val > 0) total += val;
            }
            System.out.println(total);
        }
    }
    """
    pairs = find_plagiarism_pairs(
        [
            SubmissionSnippet(1, 10, "java17", java_a),
            SubmissionSnippet(2, 11, "java17", java_b),
        ],
        min_similarity=0.5,
    )
    assert len(pairs) == 1
    assert pairs[0].similarity >= 0.8


def test_different_languages_and_same_user_are_not_compared():
    pairs = find_plagiarism_pairs(
        [
            SubmissionSnippet(1, 1, "cpp17", CPP_ORIGINAL),
            SubmissionSnippet(2, 1, "cpp17", CPP_ORIGINAL),  # same user
            SubmissionSnippet(3, 2, "c11", CPP_ORIGINAL),  # different language
        ],
        min_similarity=0.1,
    )
    assert pairs == []


def test_pairs_sorted_descending_and_canonical_order():
    pairs = find_plagiarism_pairs(
        [
            SubmissionSnippet(50, 1, "cpp17", CPP_ORIGINAL),
            SubmissionSnippet(12, 2, "cpp17", CPP_COPIED_RENAMED),
        ],
        min_similarity=0.5,
    )
    assert len(pairs) == 1
    assert pairs[0].submission_a == 12 and pairs[0].submission_b == 50


def test_empty_and_tiny_programs_are_safe():
    assert fingerprint(tokenize("", "python3")) == set()
    assert compute_similarity(set(), {1, 2}) == 0.0
    fp1 = fingerprint(tokenize("x = 1", "python3"))
    fp2 = fingerprint(tokenize("y = 2", "python3"))
    assert compute_similarity(fp1, fp2) == 1.0
