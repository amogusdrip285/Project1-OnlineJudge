#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    map<int, ll> total;
    vector<pair<int, int>> ending;  // gcd and number of ranges that end here
    while (n--) {
        int x;
        cin >> x;
        vector<pair<int, int>> now{{x, 1}};
        for (auto [g, count] : ending) {
            g = __gcd(g, x);
            if (g == now.back().first) now.back().second += count;
            else now.push_back({g, count});
        }
        ending = now;
        for (auto [g, count] : ending) total[g] += count;
    }
    while (q--) {
        int d;
        cin >> d;
        auto it = total.find(d);
        cout << (it == total.end() ? 0 : it->second) << "\n";
    }
}
