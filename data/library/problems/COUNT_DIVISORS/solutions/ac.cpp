#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n;
    cin >> n;
    int count = 0;
    for (ll d = 1; d * d <= n; d++)
        if (n % d == 0) count += d * d == n ? 1 : 2;
    cout << count << "\n";
}
