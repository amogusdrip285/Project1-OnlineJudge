#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<array<int, 2>> next(1);
    vector<int> count(1);
    ll pairs = 0;
    while (n--) {
        int x;
        cin >> x;
        int node = 0;
        for (int b = 29; b >= 0; b--) {
            int own = x >> b & 1;
            if (k >> b & 1) {
                if (next[node][own]) pairs += count[next[node][own]];
                node = next[node][own ^ 1];
            } else {
                node = next[node][own];
            }
            if (node == 0) break;
        }
        node = 0;
        for (int b = 29; b >= 0; b--) {
            int own = x >> b & 1;
            if (next[node][own] == 0) {
                next[node][own] = next.size();
                next.push_back({});
                count.push_back(0);
            }
            node = next[node][own];
            count[node]++;
        }
    }
    cout << pairs << "\n";
}
