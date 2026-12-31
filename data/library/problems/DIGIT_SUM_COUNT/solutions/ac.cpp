#include <iostream>
#include <string>
#include <vector>

// Numbers from 0 to n with digit sum s.
long long count(long long n, int s) {
    if (n < 0) return 0;
    // below[d]: prefixes that are already smaller than the same prefix of n, with digit sum d.
    std::vector<long long> below(201);
    int equal = 0;
    for (char c : std::to_string(n)) {
        std::vector<long long> next(201);
        for (int d = 0; d <= 200; d++)
            for (int digit = 0; digit <= 9 && d + digit <= 200; digit++) next[d + digit] += below[d];
        for (int digit = 0; digit < c - '0'; digit++) next[equal + digit]++;
        equal += c - '0';
        below = next;
    }
    return below[s] + (equal == s);
}

int main() {
    long long a, b;
    int s;
    std::cin >> a >> b >> s;
    std::cout << count(b, s) - count(a - 1, s) << "\n";
}
