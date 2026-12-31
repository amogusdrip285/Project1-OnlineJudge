#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> rows(n), columns(n), diagonals(2);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
            ll x;
            cin >> x;
            rows[i] += x;
            columns[j] += x;
            if (i == j) diagonals[0] += x;
            if (i + j == n - 1) diagonals[1] += x;
        }
    set<ll> sums(rows.begin(), rows.end());
    sums.insert(columns.begin(), columns.end());
    sums.insert(diagonals.begin(), diagonals.end());
    cout << (sums.size() == 1 ? "YES" : "NO") << "\n";
}
