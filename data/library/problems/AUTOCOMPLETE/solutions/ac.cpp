#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<array<int, 26>> next(1);
    vector<int> count(1);
    string s;
    while (n--) {
        cin >> s;
        int node = 0;
        for (char c : s) {
            if (!next[node][c - 'a']) {
                next[node][c - 'a'] = next.size();
                next.push_back({});
                count.push_back(0);
            }
            node = next[node][c - 'a'];
            count[node]++;
        }
    }
    while (q--) {
        cin >> s;
        int node = 0;
        for (char c : s)
            if (!(node = next[node][c - 'a'])) break;
        cout << count[node] << "\n";
    }
}
