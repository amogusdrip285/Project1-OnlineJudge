#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<ll, ll>> tasks(n);
    for (auto& [deadline, time] : tasks) cin >> time >> deadline;
    sort(tasks.begin(), tasks.end());
    ll now = 0, worst = 0;
    for (auto [deadline, time] : tasks) {
        now += time;
        worst = max(worst, now - deadline);
    }
    cout << worst << "\n";
}
