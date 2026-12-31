#include <bits/stdc++.h>
using namespace std;
using ll = long long;

// Good numbers from 0 to x
ll good(ll x) {
    string s = to_string(x);
    ll one = 0, other = 0;  // smaller than the beginning of x; last digit is 1 or not
    bool tight = true;
    for (size_t i = 0; i < s.size(); i++) {
        int digit = s[i] - '0';
        ll next_one = one + other, next_other = 8 * one + 9 * other;
        if (tight) {
            bool after_one = i > 0 && s[i - 1] == '1';
            for (int d = 0; d < digit; d++) {
                if (d == 3 && after_one) continue;
                (d == 1 ? next_one : next_other)++;
            }
            if (digit == 3 && after_one) tight = false;
        }
        one = next_one, other = next_other;
    }
    return one + other + tight;
}

int main() {
    int t;
    cin >> t;
    while (t--) {
        ll a, b;
        cin >> a >> b;
        cout << good(b) - good(a - 1) << "\n";
    }
}
