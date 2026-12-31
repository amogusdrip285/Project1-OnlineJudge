#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<vector<int>> children(n + 1);
    for (int i = 2; i <= n; i++) {
        int p;
        cin >> p;
        children[p].push_back(i);
    }
    vector<int> now{1};
    while (!now.empty()) {
        cout << now.size() << " ";
        vector<int> next;
        for (int x : now) next.insert(next.end(), children[x].begin(), children[x].end());
        now = next;
    }
    cout << "\n";
}
