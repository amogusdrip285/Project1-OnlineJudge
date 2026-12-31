#include <bits/stdc++.h>
using namespace std;
using ll = long long;

using Item = pair<ll, ll>;

vector<Item> choices(const vector<Item>& items) {
    vector<Item> all{{0, 0}};
    for (auto [weight, value] : items) {
        size_t size = all.size();
        for (size_t i = 0; i < size; i++) all.push_back({all[i].first + weight, all[i].second + value});
    }
    sort(all.begin(), all.end());
    return all;
}

int main() {
    int n;
    ll w, best = 0;
    cin >> n >> w;
    vector<Item> items(n);
    for (auto& [weight, value] : items) cin >> weight >> value;
    vector<Item> p = choices({items.begin(), items.begin() + n / 2});
    vector<Item> q = choices({items.begin() + n / 2, items.end()});
    size_t j = 0;
    ll partner = 0;
    for (size_t i = p.size(); i-- > 0;) {
        if (p[i].first > w) continue;
        for (; j < q.size() && p[i].first + q[j].first <= w; j++) partner = max(partner, q[j].second);
        best = max(best, p[i].second + partner);
    }
    cout << best << "\n";
}
