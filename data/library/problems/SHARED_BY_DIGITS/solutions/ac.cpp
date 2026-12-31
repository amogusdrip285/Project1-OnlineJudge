#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int place[2521];
vector<int> multiples;
ll known[19][48][2520];

// Ways to add `left` digits freely, if the digits so far have this common multiple and remainder
ll ways(int left, int multiple, int rest) {
    if (left == 0) return rest % multiple == 0;
    ll& result = known[left][place[multiple]][rest];
    if (result >= 0) return result;
    result = 0;
    for (int d = 0; d < 10; d++) result += ways(left - 1, d == 0 ? multiple : multiple / __gcd(multiple, d) * d, (rest * 10 + d) % 2520);
    return result;
}

ll friendly(ll x) {  // from 0 to x
    string s = to_string(x);
    ll count = 0;
    int multiple = 1, rest = 0;
    for (size_t i = 0; i < s.size(); i++) {
        int digit = s[i] - '0';
        for (int d = 0; d <= digit; d++) {
            int after = d == 0 ? multiple : multiple / __gcd(multiple, d) * d;
            if (d < digit) {
                count += ways(s.size() - i - 1, after, (rest * 10 + d) % 2520);
            } else {
                multiple = after;
                rest = (rest * 10 + d) % 2520;
                break;
            }
        }
    }
    return count + (rest % multiple == 0);
}

int main() {
    for (int x = 1; x <= 2520; x++)
        if (2520 % x == 0) place[x] = multiples.size(), multiples.push_back(x);
    memset(known, -1, sizeof known);
    int t;
    cin >> t;
    while (t--) {
        ll a, b;
        cin >> a >> b;
        cout << friendly(b) - friendly(a - 1) << "\n";
    }
}
