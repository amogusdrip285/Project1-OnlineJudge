#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, m;
vector<int> a, b, boss;
vector<char> kind;

int find_boss(int x) { return boss[x] == x ? x : boss[x] = find_boss(boss[x]); }

bool fine(int count) {
    iota(boss.begin(), boss.end(), 0);
    for (int i = 0; i < count; i++)
        if (kind[i] == '=') boss[find_boss(a[i])] = find_boss(b[i]);
    for (int i = 0; i < count; i++)
        if (kind[i] == '!' && find_boss(a[i]) == find_boss(b[i])) return false;
    return true;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m;
    a.resize(m), b.resize(m), kind.resize(m), boss.resize(n + 1);
    for (int i = 0; i < m; i++) cin >> a[i] >> kind[i] >> b[i];
    int low = 0, high = m;
    while (low < high) {
        int middle = (low + high + 1) / 2;
        if (fine(middle)) low = middle;
        else high = middle - 1;
    }
    if (low == m) cout << "OK\n";
    else cout << low + 1 << "\n";
}
