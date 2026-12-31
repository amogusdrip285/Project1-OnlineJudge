#include <bits/stdc++.h>
using namespace std;
using ll = long long;

ll a, b;
vector<ll> s;
ll count(int from, int to) {
    if (to - from < 2) return 0;
    int mid = (from + to) / 2;
    ll found = count(from, mid) + count(mid, to);
    for (int i = from, low = mid, high = mid; i < mid; i++) {
        while (low < to && s[low] - s[i] < a) low++;
        while (high < to && s[high] - s[i] <= b) high++;
        found += high - low;
    }
    inplace_merge(s.begin() + from, s.begin() + mid, s.begin() + to);
    return found;
}
int main() {
    int n;
    cin >> n >> a >> b;
    s.resize(n + 1);
    for (int i = 1; i <= n; i++) cin >> s[i], s[i] += s[i - 1];
    cout << count(0, n + 1) << "\n";
}
