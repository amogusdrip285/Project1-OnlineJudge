#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n;
    cin >> n;
    int root = 1;
    while ((ll)(root + 1) * (root + 1) <= n) root++;
    vector<int> sign(root + 1);
    sign[1] = 1;
    for (int d = 1; d <= root; d++)
        for (int m = 2 * d; m <= root && sign[d] != 0; m += d) sign[m] -= sign[d];
    ll count = 0;
    for (ll d = 1; d <= root; d++) count += sign[d] * (n / (d * d));
    cout << count << "\n";
}
