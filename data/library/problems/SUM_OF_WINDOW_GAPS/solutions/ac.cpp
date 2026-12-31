#include <bits/stdc++.h>
using namespace std;
using ll = long long;

ll sum_of_maxima(const vector<ll>& a, int k) {
    deque<int> window;
    ll sum = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        while (!window.empty() && a[window.back()] <= a[i]) window.pop_back();
        window.push_back(i);
        if (window.front() == i - k) window.pop_front();
        if (i >= k - 1) sum += a[window.front()];
    }
    return sum;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<ll> a(n);
    for (ll& x : a) cin >> x;
    ll sum = sum_of_maxima(a, k);
    for (ll& x : a) x = -x;
    cout << sum + sum_of_maxima(a, k) << "\n";
}
