#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<vector<int>> from;
vector<ll> memo;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> next(n + 1);
    vector<int> waits(n + 1);
    while (m--) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        waits[b]++;
    }
    vector<int> ready;
    for (int i = 1; i <= n; i++)
        if (!waits[i]) ready.push_back(i);
    vector<ll> ways(n + 1);
    ways[1] = 1;
    for (size_t i = 0; i < ready.size(); i++)
        for (int y : next[ready[i]]) {
            ways[y] = (ways[y] + ways[ready[i]]) % 1000000007;
            if (--waits[y] == 0) ready.push_back(y);
        }
    cout << ways[n] << "\n";
}
