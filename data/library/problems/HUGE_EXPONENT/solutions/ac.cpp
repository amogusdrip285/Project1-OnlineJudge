#include <bits/stdc++.h>
using namespace std;
using ll = long long;

ll m;

ll power(ll a, int e) {
    ll result = 1 % m;
    for (; e > 0; e /= 2) {
        if (e % 2 == 1) result = result * a % m;
        a = a * a % m;
    }
    return result;
}

int main() {
    ll a;
    string b;
    cin >> a >> m >> b;
    a %= m;
    ll result = 1 % m;
    for (char digit : b) result = power(result, 10) * power(a, digit - '0') % m;
    cout << result << "\n";
}
