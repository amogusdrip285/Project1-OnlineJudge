#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    cin >> s;
    int n = s.size();
    const ll MOD = (1LL << 61) - 1, BASE = 911382323;
    auto times = [&](ll a, ll b) { return ll((__int128)a * b % MOD); };
    vector<ll> hash(n + 1), power(n + 1, 1);
    for (int i = 0; i < n; i++) {
        hash[i + 1] = (times(hash[i], BASE) + s[i]) % MOD;
        power[i + 1] = times(power[i], BASE);
    }
    auto repeat = [&](int k) {  // first place of a piece of length k that occurs again, or -1
        vector<pair<ll, int>> pieces;
        for (int i = 0; i + k <= n; i++) pieces.push_back({(hash[i + k] - times(hash[i], power[k]) + MOD) % MOD, i});
        sort(pieces.begin(), pieces.end());
        int first = n;
        for (size_t i = 1; i < pieces.size(); i++)
            if (pieces[i].first == pieces[i - 1].first) first = min(first, pieces[i - 1].second);
        return first == n ? -1 : first;
    };
    int low = 0, high = n - 1;
    while (low < high) {
        int k = (low + high + 1) / 2;
        if (repeat(k) >= 0) low = k;
        else high = k - 1;
    }
    cout << (low == 0 ? "-1" : s.substr(repeat(low), low)) << "\n";
}
