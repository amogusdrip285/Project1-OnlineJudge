#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, sum = 0;
    cin >> n;
    for (ll d = 1; d * d <= n; d++)
        if (n % d == 0) {
            sum += d;
            if (d * d != n) sum += n / d;
        }
    sum -= n;
    cout << (sum == n ? "PERFECT" : sum < n ? "POOR" : "RICH") << "\n";
}
