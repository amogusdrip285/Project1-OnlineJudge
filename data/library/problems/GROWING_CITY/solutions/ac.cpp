#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> parent, size_;
int find(int x) { return parent[x] == x ? x : parent[x] = find(parent[x]); }
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    parent.resize(n + 1);
    size_.assign(n + 1, 1);
    iota(parent.begin(), parent.end(), 0);
    int groups = n, largest = 1;
    while (m--) {
        int a, b;
        cin >> a >> b;
        a = find(a), b = find(b);
        if (a != b) {
            if (size_[a] < size_[b]) swap(a, b);
            parent[b] = a;
            size_[a] += size_[b];
            largest = max(largest, size_[a]);
            groups--;
        }
        cout << groups << " " << largest << "\n";
    }
}
