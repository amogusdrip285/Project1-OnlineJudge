#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> s(n), left, right;
    for (ll& x : s) cin >> x;
    for (ll x : s)
        for (ll y : s)
            for (ll z : s) {
                left.push_back(x * y + z);
                if (x != 0) right.push_back(x * (y + z));
            }
    sort(left.begin(), left.end());
    sort(right.begin(), right.end());
    ll ways = 0;
    for (size_t i = 0, j = 0; i < left.size();) {
        size_t same = i;
        while (same < left.size() && left[same] == left[i]) same++;
        while (j < right.size() && right[j] < left[i]) j++;
        size_t from = j;
        while (j < right.size() && right[j] == left[i]) j++;
        ways += ll(same - i) * ll(j - from);
        i = same;
    }
    cout << ways << "\n";
}
