#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int t;
    cin >> t;
    while (t--) {
        ll n, m;
        cin >> n >> m;
        vector<ll> products{1};
        auto add = [&](ll p) {
            size_t size = products.size();
            for (size_t i = 0; i < size; i++) products.push_back(-p * products[i]);
        };
        for (ll p = 2; p * p <= m; p++) {
            if (m % p) continue;
            add(p);
            while (m % p == 0) m /= p;
        }
        if (m > 1) add(m);
        ll count = 0;
        for (ll d : products) count += n / d;
        cout << count << "\n";
    }
}
