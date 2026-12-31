#include <iostream>
#include <vector>

std::vector<int> a, buffer;

long long count(int left, int right) {
    if (right - left < 2) return 0;
    int middle = (left + right) / 2;
    long long total = count(left, middle) + count(middle, right);
    int i = left, j = middle, k = left;
    while (i < middle || j < right) {
        if (j == right || (i < middle && a[i] <= a[j])) {
            buffer[k++] = a[i++];
        } else {
            total += middle - i;
            buffer[k++] = a[j++];
        }
    }
    for (k = left; k < right; k++) a[k] = buffer[k];
    return total;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    a.resize(n);
    buffer.resize(n);
    for (int &x : a) std::cin >> x;
    std::cout << count(0, n) << "\n";
}
