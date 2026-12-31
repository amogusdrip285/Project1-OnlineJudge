#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> a(n);
    map<int, int> count;
    for (int& x : a) {
        cin >> x;
        count[x]++;
    }
    vector<pair<int, int>> order;
    for (auto [x, c] : count) order.push_back({-c, x});
    sort(order.begin(), order.end());
    for (auto [c, x] : order)
        for (int i = 0; i < -c; i++) cout << x << " ";
    cout << "\n";
}
