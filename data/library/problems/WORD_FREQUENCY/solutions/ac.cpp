#include <algorithm>
#include <iostream>
#include <map>
#include <string>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::map<std::string, int> count;
    std::string word;
    while (n--) {
        std::cin >> word;
        count[word]++;
    }
    std::vector<std::pair<std::string, int>> words(count.begin(), count.end());
    std::stable_sort(words.begin(), words.end(),
                     [](const auto &a, const auto &b) { return a.second > b.second; });
    for (auto &[text, times] : words) std::cout << text << " " << times << "\n";
}
