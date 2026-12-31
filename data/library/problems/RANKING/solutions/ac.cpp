#include <algorithm>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<std::pair<int, std::string>> people(n);
    for (auto &[score, name] : people) {
        std::cin >> name >> score;
        score = -score;  // so that the usual order puts high scores first
    }
    std::sort(people.begin(), people.end());
    for (auto &[score, name] : people) std::cout << name << " " << -score << "\n";
}
