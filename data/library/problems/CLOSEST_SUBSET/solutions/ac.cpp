#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<ll> sums(const vector<ll>& a) {
    vector<ll> all{0};
    for (ll x : a) {
        vector<ll> more(all), merged;
        for (ll& s : more) s += x;
        merge(all.begin(), all.end(), more.begin(), more.end(), back_inserter(merged));
        all = merged;
    }
    return all;
}

int main() {
    int n;
    ll t;
    cin >> n >> t;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    vector<ll> p = sums({a.begin(), a.begin() + n / 2}), q = sums({a.begin() + n / 2, a.end()});
    ll best = t;
    int j = q.size() - 1;
    for (ll x : p) {
        while (j > 0 && x + q[j] > t) j--;
        best = min(best, abs(x + q[j] - t));
        if (j + 1 < (int)q.size()) best = min(best, abs(x + q[j + 1] - t));
    }
    cout << best << "\n";
}
