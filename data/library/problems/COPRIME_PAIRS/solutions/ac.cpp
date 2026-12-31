#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    const int N = 1000000;
    vector<ll> count(N + 1), pairs(N + 1);
    int n, x;
    cin >> n;
    while (cin >> x) count[x]++;
    for (int d = N; d > 0; d--) {
        ll divisible = 0;
        for (int k = d; k <= N; k += d) {
            divisible += count[k];
            if (k > d) pairs[d] -= pairs[k];
        }
        pairs[d] += divisible * (divisible - 1) / 2;
    }
    cout << pairs[1] << "\n";
}
