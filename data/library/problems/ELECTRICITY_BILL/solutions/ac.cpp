#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, total = 0;
    cin >> n;
    if (n > 200) total += (n - 200) * 2800, n = 200;
    if (n > 100) total += (n - 100) * 2200, n = 100;
    if (n > 50) total += (n - 50) * 1900, n = 50;
    cout << total + n * 1800 << "\n";
}
