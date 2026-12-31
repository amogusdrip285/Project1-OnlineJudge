#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string k;
    int d;
    cin >> k >> d;
    const int MOD = 1000000007;
    vector<int> count(d);
    int own = 0;
    for (char c : k) {
        vector<int> next(d);
        for (int sum = 0; sum < d; sum++)
            for (int x = 0; x < 10; x++) {
                int& to = next[(sum + x) % d];
                to = (to + count[sum]) % MOD;
            }
        for (int x = 0; x < c - '0'; x++) next[(own + x) % d]++;
        own = (own + c - '0') % d;
        count = next;
    }
    cout << (count[0] + (own == 0) - 1 + MOD) % MOD << "\n";
}
