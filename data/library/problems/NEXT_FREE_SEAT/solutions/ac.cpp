#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> next_free;

int find_free(int x) { return next_free[x] == x ? x : next_free[x] = find_free(next_free[x]); }

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    next_free.resize(n + 1);
    iota(next_free.begin(), next_free.end(), 0);
    while (m--) {
        int wish;
        cin >> wish;
        int seat = find_free(wish % n);
        cout << (seat == 0 ? n : seat) << " ";
        next_free[seat] = (seat + 1) % n;
        if (n == 1) break;
    }
    cout << "\n";
}
