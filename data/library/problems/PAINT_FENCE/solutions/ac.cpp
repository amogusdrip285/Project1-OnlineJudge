#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<int> change(n + 2);
    while (m--) {
        int l, r;
        cin >> l >> r;
        change[l]++;
        change[r + 1]--;
    }
    int coats = 0, boards = 0;
    for (int i = 1; i <= n; i++) {
        coats += change[i];
        boards += coats == k;
    }
    cout << boards << "\n";
}
