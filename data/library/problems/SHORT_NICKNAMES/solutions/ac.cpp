#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<string> names(n);
    vector<array<int, 26>> next(1);
    vector<int> count(1);
    for (string& s : names) {
        cin >> s;
        int node = 0;
        for (char c : s) {
            if (next[node][c - 'a'] == 0) {
                next[node][c - 'a'] = next.size();
                next.push_back({});
                count.push_back(0);
            }
            node = next[node][c - 'a'];
            count[node]++;
        }
    }
    for (string& s : names) {
        int node = 0;
        for (char c : s) {
            cout << c;
            node = next[node][c - 'a'];
            if (count[node] == 1) break;
        }
        cout << "\n";
    }
}
