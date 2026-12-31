#include <algorithm>
#include <iostream>

int main() {
    long long s[3];
    std::cin >> s[0] >> s[1] >> s[2];
    std::sort(s, s + 3);
    if (s[0] + s[1] <= s[2]) std::cout << "INVALID\n";
    else if (s[0] == s[2]) std::cout << "EQUILATERAL\n";
    else if (s[0] == s[1] || s[1] == s[2]) std::cout << "ISOSCELES\n";
    else std::cout << "SCALENE\n";
}
