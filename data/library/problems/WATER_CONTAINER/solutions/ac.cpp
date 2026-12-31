#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> h(n);
    for (ll& x : h) cin >> x;
    ll best = 0;
    for (int i = 0, j = n - 1; i < j;) {
        best = max(best, (j - i) * min(h[i], h[j]));
        if (h[i] < h[j]) i++;
        else j--;
    }
    cout << best << "\n";
}
