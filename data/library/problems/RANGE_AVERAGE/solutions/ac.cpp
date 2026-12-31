#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    ll k;
    cin >> n >> k;
    vector<ll> p(n + 1);
    for (int i = 1; i <= n; i++) {
        cin >> p[i];
        p[i] += p[i - 1] - k;
    }
    // Only starts whose prefix sum is smaller than all before them can be best.
    vector<int> starts;
    for (int i = 0; i <= n; i++)
        if (starts.empty() || p[i] < p[starts.back()]) starts.push_back(i);
    int best = 0;
    for (int i = n; i >= 0; i--)
        while (!starts.empty() && p[starts.back()] <= p[i]) {
            best = max(best, i - starts.back());
            starts.pop_back();
        }
    cout << best << "\n";
}
