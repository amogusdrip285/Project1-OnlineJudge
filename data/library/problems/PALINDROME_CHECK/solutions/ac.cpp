#include <cctype>
#include <iostream>
#include <string>

int main() {
    std::string line;
    std::getline(std::cin, line);
    int left = 0, right = (int)line.size() - 1;
    bool ok = true;
    while (left < right) {
        if (!std::isalnum((unsigned char)line[left])) left++;
        else if (!std::isalnum((unsigned char)line[right])) right--;
        else if (std::tolower(line[left++]) != std::tolower(line[right--])) {
            ok = false;
            break;
        }
    }
    std::cout << (ok ? "YES" : "NO") << "\n";
}
