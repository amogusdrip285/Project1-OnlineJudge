#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::string s;
    std::cin >> s;
    std::vector<int> count(256);
    int left = 0, best = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        count[(unsigned char)s[right]]++;
        while (count[(unsigned char)s[right]] > 1) count[(unsigned char)s[left++]]--;
        best = std::max(best, right - left + 1);
    }
    std::cout << best << "\n";
}
