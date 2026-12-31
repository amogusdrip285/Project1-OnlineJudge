#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<set<int>> box(n + 1);
    for (int i = 1; i <= n; i++) {
        int colour;
        cin >> colour;
        box[i].insert(colour);
    }
    while (q--) {
        int a, b;
        cin >> a >> b;
        if (box[a].size() > box[b].size()) swap(box[a], box[b]);
        box[b].insert(box[a].begin(), box[a].end());
        box[a].clear();
        cout << box[b].size() << "\n";
    }
}
