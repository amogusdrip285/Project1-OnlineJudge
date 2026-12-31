#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, d, best = 0;
    cin >> n >> d;
    vector<int> a(n);
    deque<int> high, low;
    for (int r = 0, l = 0; r < n; r++) {
        cin >> a[r];
        while (!high.empty() && a[high.back()] <= a[r]) high.pop_back();
        while (!low.empty() && a[low.back()] >= a[r]) low.pop_back();
        high.push_back(r), low.push_back(r);
        while (a[high.front()] - a[low.front()] > d) {
            l = min(high.front(), low.front()) + 1;
            if (high.front() < l) high.pop_front();
            if (low.front() < l) low.pop_front();
        }
        best = max(best, r - l + 1);
    }
    cout << best << "\n";
}
