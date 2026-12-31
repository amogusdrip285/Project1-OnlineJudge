#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, d, total = 0;
    cin >> n >> d;
    for (ll place = 1; place <= n; place *= 10) {
        ll left = n / (10 * place), digit = n / place % 10, right = n % place;
        if (d == 0) left--;
        total += left * place + (digit > d ? place : digit == d ? right + 1 : 0);
    }
    cout << total << "\n";
}
