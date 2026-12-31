#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> h(n + 1);
    for (int i = 0; i < n; i++) cin >> h[i];
    vector<int> open;
    ll best = 0;
    for (int i = 0; i <= n; i++) {
        while (!open.empty() && h[open.back()] >= h[i]) {
            ll height = h[open.back()];
            open.pop_back();
            best = max(best, height * (i - (open.empty() ? 0 : open.back() + 1)));
        }
        open.push_back(i);
    }
    cout << best << "\n";
}
