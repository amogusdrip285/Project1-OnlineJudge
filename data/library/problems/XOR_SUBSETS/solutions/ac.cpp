#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<ll> xors(const vector<ll>& a) {
    vector<ll> all{0};
    for (ll x : a) {
        size_t size = all.size();
        for (size_t i = 0; i < size; i++) all.push_back(all[i] ^ x);
    }
    sort(all.begin(), all.end());
    return all;
}

int main() {
    int n;
    ll x, ways = 0;
    cin >> n >> x;
    vector<ll> a(n);
    for (ll& y : a) cin >> y;
    vector<ll> p = xors({a.begin(), a.begin() + n / 2}), q = xors({a.begin() + n / 2, a.end()});
    for (size_t i = 0; i < p.size();) {
        size_t same = i;
        while (same < p.size() && p[same] == p[i]) same++;
        auto range = equal_range(q.begin(), q.end(), p[i] ^ x);
        ways += ll(same - i) * (range.second - range.first);
        i = same;
    }
    cout << ways << "\n";
}
