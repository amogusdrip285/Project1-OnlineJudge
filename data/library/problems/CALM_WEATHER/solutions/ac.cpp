#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    ll d;
    cin >> n >> d;
    vector<ll> a(n);
    deque<int> high, low;
    int best = 0;
    for (int left = 0, i = 0; i < n; i++) {
        cin >> a[i];
        while (!high.empty() && a[high.back()] <= a[i]) high.pop_back();
        while (!low.empty() && a[low.back()] >= a[i]) low.pop_back();
        high.push_back(i);
        low.push_back(i);
        while (a[high.front()] - a[low.front()] > d) {
            left++;
            if (high.front() < left) high.pop_front();
            if (low.front() < left) low.pop_front();
        }
        best = max(best, i - left + 1);
    }
    cout << best << "\n";
}
