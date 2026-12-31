#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll d, n, m;
    cin >> d >> n >> m;
    // block: d repeated 2^i times; shift: 10^(2^i)
    ll block = d % m, shift = 10 % m, result = 0;
    for (; n > 0; n /= 2) {
        if (n % 2 == 1) result = (result * shift + block) % m;
        block = (block * shift + block) % m;
        shift = shift * shift % m;
    }
    cout << result << "\n";
}
