#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> boss;

int find_boss(int x) { return boss[x] == x ? x : boss[x] = find_boss(boss[x]); }

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k, islands = 0;
    cin >> n >> m >> k;
    int w = m + 2;
    boss.assign((n + 2) * w, -1);
    while (k--) {
        int y, x;
        cin >> y >> x;
        int p = y * w + x;
        if (boss[p] == -1) {
            boss[p] = p;
            islands++;
            for (int q : {p - 1, p + 1, p - w, p + w})
                if (boss[q] != -1 && find_boss(q) != find_boss(p)) boss[find_boss(q)] = find_boss(p), islands--;
        }
        cout << islands << "\n";
    }
}
