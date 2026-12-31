#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<int, int>> slots(n), merged;
    for (auto& [a, b] : slots) cin >> a >> b;
    sort(slots.begin(), slots.end());
    for (auto [a, b] : slots) {
        if (!merged.empty() && a <= merged.back().second)
            merged.back().second = max(merged.back().second, b);
        else
            merged.push_back({a, b});
    }
    cout << merged.size() << "\n";
    for (auto [a, b] : merged) cout << a << " " << b << "\n";
}
