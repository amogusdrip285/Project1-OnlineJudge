#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<ll> sums(const vector<ll>& a) {
    vector<ll> all{0};
    for (ll x : a) {
        size_t size = all.size();
        for (size_t i = 0; i < size; i++) all.push_back(all[i] + x);
    }
    sort(all.begin(), all.end());
    return all;
}
int main() {
    int n;
    cin >> n;
    vector<ll> a(n);
    ll total = 0;
    for (ll& x : a) cin >> x, total += x;
    auto left = sums({a.begin(), a.begin() + n / 2}), right = sums({a.begin() + n / 2, a.end()});
    ll best = total;
    size_t j = right.size() - 1;
    for (ll x : left) {
        while (j > 0 && 2 * (x + right[j]) > total) j--;
        if (2 * (x + right[j]) <= total) best = min(best, total - 2 * (x + right[j]));
    }
    cout << best << "\n";
}
