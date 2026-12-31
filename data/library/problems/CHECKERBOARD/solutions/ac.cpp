#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    for (int y = 0; y < n * k; y++) {
        for (int x = 0; x < m * k; x++) cout << ((y / k + x / k) % 2 == 0 ? '#' : '.');
        cout << "\n";
    }
}
