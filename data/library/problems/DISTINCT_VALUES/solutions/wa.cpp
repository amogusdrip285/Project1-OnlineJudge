// Wrong: counts changes without sorting first.
#include <iostream>

int main() {
    int n, x, last = 0, count = 0;
    std::cin >> n;
    for (int i = 0; i < n; i++) {
        std::cin >> x;
        if (i == 0 || x != last) count++;
        last = x;
    }
    std::cout << count << "\n";
}
