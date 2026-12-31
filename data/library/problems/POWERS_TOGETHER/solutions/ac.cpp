#include <bits/stdc++.h>
using namespace std;
using ll = long long;

// The sum of the first n powers, and a^n
pair<ll, ll> solve(ll a, ll n, ll m) {
    if (n == 0) return {0, 1 % m};
    auto [sum, power] = solve(a, n / 2, m);
    sum = (sum + sum * power) % m;
    power = power * power % m;
    if (n % 2 == 1) sum = (sum + power) % m, power = power * a % m;
    return {sum, power};
}

int main() {
    int t;
    cin >> t;
    while (t--) {
        ll a, n, m;
        cin >> a >> n >> m;
        cout << solve(a % m, n, m).first << "\n";
    }
}
