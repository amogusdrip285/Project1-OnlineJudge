#include <iostream>
#include <string>

int main() {
    long long k;
    std::string text;
    std::cin >> k >> std::ws;
    std::getline(std::cin, text);
    k %= 26;
    for (char &c : text) {
        if (c >= 'a' && c <= 'z') c = char('a' + (c - 'a' + k) % 26);
        else if (c >= 'A' && c <= 'Z') c = char('A' + (c - 'A' + k) % 26);
    }
    std::cout << text << "\n";
}
