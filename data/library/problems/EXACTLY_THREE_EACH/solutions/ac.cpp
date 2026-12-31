#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> a(n);
    for (int& x : a) cin >> x;
    vector<int> values = a;
    sort(values.begin(), values.end());
    mt19937_64 random(20240607);
    vector<array<uint64_t, 3>> code(n);
    for (auto& [x, y, z] : code) x = random(), y = random(), z = -x - y;
    vector<uint64_t> sum(n + 1);
    vector<int> total(n), inside(n);
    for (int i = 0; i < n; i++) {
        a[i] = lower_bound(values.begin(), values.end(), a[i]) - values.begin();
        sum[i + 1] = sum[i] + code[a[i]][total[a[i]]++ % 3];
    }
    unordered_map<uint64_t, int> starts;
    ll count = 0;
    for (int r = 0, l = 0; r < n; r++) {
        starts[sum[r]]++;
        inside[a[r]]++;
        while (inside[a[r]] > 3) {
            starts[sum[l]]--;
            inside[a[l++]]--;
        }
        auto it = starts.find(sum[r + 1]);
        if (it != starts.end()) count += it->second;
    }
    cout << count << "\n";
}
