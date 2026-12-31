#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, k;
    cin >> n >> k;
    vector<ll> sum(n + 1);
    deque<int> window{0};
    ll best = LLONG_MIN;
    for (int i = 1; i <= n; i++) {
        cin >> sum[i];
        sum[i] += sum[i - 1];
        if (window.front() < i - k) window.pop_front();
        best = max(best, sum[i] - sum[window.front()]);
        while (!window.empty() && sum[window.back()] >= sum[i]) window.pop_back();
        window.push_back(i);
    }
    cout << best << "\n";
}
