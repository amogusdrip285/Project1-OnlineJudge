#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Part {
    map<int, int> count;
    int most = 0;
    ll sum = 0;
    void add(int colour, int times) {
        int now = count[colour] += times;
        if (now > most) most = now, sum = 0;
        if (now == most) sum += colour;
    }
};
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<Part> part(n + 1);
    for (int i = 1; i <= n; i++) {
        int colour;
        cin >> colour;
        part[i].add(colour, 1);
    }
    vector<vector<int>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<int> parent(n + 1), order{1};
    for (int i = 0; i < (int)order.size(); i++)
        for (int y : next[order[i]])
            if (y != parent[order[i]]) parent[y] = order[i], order.push_back(y);
    vector<ll> answer(n + 1);
    for (int i = n - 1; i >= 0; i--) {
        int x = order[i], p = parent[x];
        answer[x] = part[x].sum;
        if (part[p].count.size() < part[x].count.size()) swap(part[p], part[x]);
        for (auto [colour, times] : part[x].count) part[p].add(colour, times);
        part[x] = Part();
    }
    for (int i = 1; i <= n; i++) cout << answer[i] << " ";
    cout << "\n";
}
