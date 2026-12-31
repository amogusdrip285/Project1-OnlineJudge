#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, total = 0;
    cin >> n;
    n++;
    for (ll half = 1; half < n; half *= 2)
        total += n / (2 * half) * half + max(0LL, n % (2 * half) - half);
    cout << total << "\n";
}
