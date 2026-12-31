#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<ll> a;

ll crashes(int from, int to) {
    if (to - from < 2) return 0;
    int middle = (from + to) / 2;
    ll count = crashes(from, middle) + crashes(middle, to);
    for (int i = from, j = middle; i < middle; i++) {
        while (j < to && a[i] > 2 * a[j]) j++;
        count += j - middle;
    }
    inplace_merge(a.begin() + from, a.begin() + middle, a.begin() + to);
    return count;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    a.resize(n);
    for (ll& x : a) cin >> x;
    cout << crashes(0, n) << "\n";
}
