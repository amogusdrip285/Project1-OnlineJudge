#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<array<ll, 3>> jobs(n);
    for (auto& [b, a, p] : jobs) cin >> a >> b >> p;
    sort(jobs.begin(), jobs.end());
    vector<ll> best(n + 1);
    for (int i = 0; i < n; i++) {
        auto [b, a, p] = jobs[i];
        int before = lower_bound(jobs.begin(), jobs.end(), array<ll, 3>{a, 0, 0}) - jobs.begin();
        best[i + 1] = max(best[i], best[before] + p);
    }
    cout << best[n] << "\n";
}
