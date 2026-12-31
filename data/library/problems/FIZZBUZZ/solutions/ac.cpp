#include <iostream>
#include <string>

int main() {
    int n;
    std::cin >> n;
    for (int i = 1; i <= n; i++) {
        std::string word;
        if (i % 3 == 0) word += "Fizz";
        if (i % 5 == 0) word += "Buzz";
        if (word.empty()) word = std::to_string(i);
        std::cout << word << "\n";
    }
}
