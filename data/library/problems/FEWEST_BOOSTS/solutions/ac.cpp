#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll limit;
    cin >> n >> limit;
    const ll FAR = LLONG_MAX / 2;
    vector<ll> time(n + 2, FAR);
    time[0] = 0;
    for (int i = 1; i <= n; i++) {
        ll t, s;
        cin >> t >> s;
        for (int used = (i + 1) / 2; used >= 0; used--)
            time[used] = min(min(time[used] + t, FAR), used > 0 ? time[used - 1] + s : FAR);
    }
    for (int used = 0; used <= n; used++)
        if (time[used] <= limit) {
            cout << used << "\n";
            return 0;
        }
    cout << "-1\n";
}
