#include <iostream>
#include <string>

int main() {
    std::string s, expected;
    std::cin >> s;
    for (char c : s) {
        if (c == '(') expected += ')';
        else if (c == '[') expected += ']';
        else if (c == '{') expected += '}';
        else if (!expected.empty() && expected.back() == c) expected.pop_back();
        else {
            std::cout << "NO\n";
            return 0;
        }
    }
    std::cout << (expected.empty() ? "YES" : "NO") << "\n";
}
