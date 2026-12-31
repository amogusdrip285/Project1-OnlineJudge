#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string text;
    int k;
    cin >> text >> k;
    vector<array<int, 26>> next(1);
    vector<bool> end(1);
    while (k--) {
        string s;
        cin >> s;
        int node = 0;
        for (char c : s) {
            if (next[node][c - 'a'] == 0) {
                next[node][c - 'a'] = next.size();
                next.push_back({});
                end.push_back(false);
            }
            node = next[node][c - 'a'];
        }
        end[node] = true;
    }
    int n = text.size();
    vector<int> ways(n + 1);
    ways[n] = 1;
    for (int i = n - 1; i >= 0; i--)
        for (int j = i, node = 0; j < n; j++) {
            node = next[node][text[j] - 'a'];
            if (node == 0) break;
            if (end[node]) ways[i] = (ways[i] + ways[j + 1]) % 1000000007;
        }
    cout << ways[0] << "\n";
}
