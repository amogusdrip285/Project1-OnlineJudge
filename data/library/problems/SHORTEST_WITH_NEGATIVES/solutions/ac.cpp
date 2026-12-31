#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll k;
    cin >> n >> k;
    vector<ll> p(n + 1);
    deque<int> starts{0};
    int best = n + 1;
    for (int i = 1; i <= n; i++) {
        cin >> p[i];
        p[i] += p[i - 1];
        while (!starts.empty() && p[i] - p[starts.front()] >= k) best = min(best, i - starts.front()), starts.pop_front();
        while (!starts.empty() && p[starts.back()] >= p[i]) starts.pop_back();
        starts.push_back(i);
    }
    cout << (best > n ? -1 : best) << "\n";
}
