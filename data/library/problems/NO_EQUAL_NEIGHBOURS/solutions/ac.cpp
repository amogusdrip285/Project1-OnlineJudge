#include <bits/stdc++.h>
using namespace std;
using ll = long long;

// Good numbers below x.
ll below(ll x) {
    string s = to_string(x);
    int n = s.size();
    vector<ll> nine(n + 1, 1);
    for (int i = 1; i <= n; i++) nine[i] = nine[i - 1] * 9;
    ll count = x > 0;  // the number 0
    for (int size = 1; size < n; size++) count += nine[size];
    for (int i = 0; i < n; i++) {
        for (char d = i == 0 ? '1' : '0'; d < s[i]; d++)
            if (i == 0 || d != s[i - 1]) count += nine[n - 1 - i];
        if (i > 0 && s[i] == s[i - 1]) break;
    }
    return count;
}
int main() {
    ll a, b;
    cin >> a >> b;
    cout << below(b + 1) - below(a) << "\n";
}
