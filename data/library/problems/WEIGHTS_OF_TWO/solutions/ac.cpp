#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n;
    cin >> n;
    for (ll w = 1; w <= n; w *= 2)
        if (n & w) cout << w << " ";
    ll lowest = n & -n, moved = n + lowest;
    ll rest = ((n ^ moved) / lowest) >> 2;
    cout << "\n" << (moved | rest) << "\n";
}
