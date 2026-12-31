#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int k;
    string s;
    cin >> k >> s;
    const ll MOD = (1LL << 61) - 1, BASE = 911382323;
    auto times = [&](ll a, ll b) { return ll((__int128)a * b % MOD); };
    ll power = 1, hash = 0;
    for (int i = 1; i < k; i++) power = times(power, BASE);
    vector<ll> hashes;
    for (int i = 0; i < (int)s.size(); i++) {
        if (i >= k) hash = (hash - times(power, s[i - k]) + MOD) % MOD;
        hash = (times(hash, BASE) + s[i]) % MOD;
        if (i >= k - 1) hashes.push_back(hash);
    }
    sort(hashes.begin(), hashes.end());
    int different = 0, most = 0, run = 0;
    for (size_t i = 0; i < hashes.size(); i++) {
        if (i == 0 || hashes[i] != hashes[i - 1]) different++, run = 0;
        most = max(most, ++run);
    }
    cout << different << " " << most << "\n";
}
