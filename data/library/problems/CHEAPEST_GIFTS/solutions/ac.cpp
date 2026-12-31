#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, v;
    cin >> n >> v;
    const ll FAR = LLONG_MAX / 2;
    vector<ll> price(v + 1, FAR);
    price[0] = 0;
    while (n--) {
        ll p;
        int value;
        cin >> p >> value;
        for (int x = v; x > 0; x--) price[x] = min(price[x], price[max(0, x - value)] + p);
    }
    cout << (price[v] == FAR ? -1 : price[v]) << "\n";
}
