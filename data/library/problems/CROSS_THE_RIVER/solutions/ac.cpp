#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<ll> best(n);
    deque<int> window;
    for (int i = 0; i < n; i++) {
        cin >> best[i];
        if (i > 0) best[i] += best[window.front()];
        while (!window.empty() && best[window.back()] <= best[i]) window.pop_back();
        window.push_back(i);
        if (window.front() == i - k) window.pop_front();
    }
    cout << best[n - 1] << "\n";
}
