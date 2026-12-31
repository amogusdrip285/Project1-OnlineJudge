#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, total = 0;
    ll d;
    cin >> n >> d;
    const ll FAR = LLONG_MAX / 2;
    vector<ll> dollars(10001, FAR);
    dollars[0] = 0;
    while (n--) {
        ll a;
        int b;
        cin >> a >> b;
        total += b;
        for (int euros = total; euros >= 0; euros--)
            dollars[euros] = min(dollars[euros] + a, euros >= b ? dollars[euros - b] : FAR);
    }
    int euros = 0;
    while (dollars[euros] > d) euros++;
    cout << euros << "\n";
}
