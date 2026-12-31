#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> below(n + 1);
    vector<int> parent(n + 1), tour, start(n + 1), size(n + 1, 1), stack{1};
    for (int i = 2; i <= n; i++) cin >> parent[i], below[parent[i]].push_back(i);
    while (!stack.empty()) {
        int x = stack.back();
        stack.pop_back();
        start[x] = tour.size();
        tour.push_back(x);
        stack.insert(stack.end(), below[x].rbegin(), below[x].rend());
    }
    for (int i = n - 1; i > 0; i--) size[parent[tour[i]]] += size[tour[i]];
    while (q--) {
        int x, k;
        cin >> x >> k;
        cout << (k > size[x] ? -1 : tour[start[x] + k - 1]) << "\n";
    }
}
