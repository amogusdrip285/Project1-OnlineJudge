#include <iostream>
#include <string>
#include <vector>

int main() {
    std::string s, p;
    std::cin >> s >> p;
    std::string joined = p + "#" + s;
    std::vector<int> border(joined.size()), places;
    for (size_t i = 1; i < joined.size(); i++) {
        int k = border[i - 1];
        while (k > 0 && joined[i] != joined[k]) k = border[k - 1];
        border[i] = k + (joined[i] == joined[k]);
        if (border[i] == (int)p.size()) places.push_back(int(i - 2 * p.size() + 1));
    }
    std::cout << places.size() << "\n";
    for (size_t i = 0; i < places.size(); i++) std::cout << (i ? " " : "") << places[i];
    std::cout << "\n";
}
