#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, m, k;
    cin >> n >> m >> k;
    ll low = 1, high = n * m;
    while (low < high) {
        ll mid = (low + high) / 2, count = 0;
        for (ll i = 1; i <= n; i++) count += min(m, mid / i);
        if (count >= k) high = mid;
        else low = mid + 1;
    }
    cout << low << "\n";
}
