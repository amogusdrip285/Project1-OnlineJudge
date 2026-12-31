#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> t(n), d(n), c(n), fine(1 << n, LLONG_MAX), day(1 << n);
    for (int i = 0; i < n; i++) cin >> t[i] >> d[i] >> c[i];
    fine[0] = 0;
    for (int done = 1; done < 1 << n; done++) {
        int first = __builtin_ctz(done);
        day[done] = day[done ^ 1 << first] + t[first];
        for (int last = 0; last < n; last++)
            if (done >> last & 1) fine[done] = min(fine[done], fine[done ^ 1 << last] + c[last] * max(0LL, day[done] - d[last]));
    }
    cout << fine.back() << "\n";
}
