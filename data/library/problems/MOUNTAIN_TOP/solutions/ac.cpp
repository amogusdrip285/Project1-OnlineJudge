#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, a, b;
    cin >> n >> a >> b;
    auto height = [&](ll x) { return x * (a - x) + b * x; };
    ll low = 1, high = n;
    while (low < high) {
        ll middle = (low + high) / 2;
        if (height(middle) < height(middle + 1)) low = middle + 1;
        else high = middle;
    }
    cout << low << "\n";
}
