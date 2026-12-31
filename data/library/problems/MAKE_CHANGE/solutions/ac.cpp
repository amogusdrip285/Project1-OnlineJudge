#include <iostream>

int main() {
    long long n, notes = 0;
    std::cin >> n;
    for (int value : {500, 200, 100, 50, 20, 10, 5, 2, 1}) {
        notes += n / value;
        n %= value;
    }
    std::cout << notes << "\n";
}
