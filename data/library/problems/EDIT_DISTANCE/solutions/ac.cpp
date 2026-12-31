#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::string s, t;
    std::cin >> s >> t;
    std::vector<int> row(t.size() + 1);
    for (size_t j = 0; j <= t.size(); j++) row[j] = (int)j;
    for (size_t i = 1; i <= s.size(); i++) {
        int diagonal = row[0];
        row[0] = (int)i;
        for (size_t j = 1; j <= t.size(); j++) {
            int change = diagonal + (s[i - 1] != t[j - 1]);
            diagonal = row[j];
            row[j] = std::min({change, row[j] + 1, row[j - 1] + 1});
        }
    }
    std::cout << row.back() << "\n";
}
