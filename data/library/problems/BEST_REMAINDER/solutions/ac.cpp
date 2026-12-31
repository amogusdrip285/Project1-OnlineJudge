#include <bits/stdc++.h>
using namespace std;
using ll = long long;

ll m;

vector<ll> sums(const vector<ll>& a) {
    vector<ll> all{0};
    for (ll x : a) {
        size_t size = all.size();
        for (size_t i = 0; i < size; i++) all.push_back((all[i] + x) % m);
    }
    sort(all.begin(), all.end());
    return all;
}

int main() {
    int n;
    cin >> n >> m;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    vector<ll> p = sums({a.begin(), a.begin() + n / 2}), q = sums({a.begin() + n / 2, a.end()});
    ll best = 0;
    int j = q.size() - 1;
    for (ll x : p) {
        while (x + q[j] >= m) j--;
        best = max(best, x + q[j]);
    }
    cout << best << "\n";
}
