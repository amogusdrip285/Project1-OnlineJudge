#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll P = 998244353;
ll power(ll a, ll b) {
    ll result = 1;
    for (; b > 0; b /= 2, a = a * a % P)
        if (b % 2) result = result * a % P;
    return result;
}
int main() {
    int n;
    cin >> n;
    vector<vector<ll>> a(n, vector<ll>(n + 1));
    for (auto& row : a)
        for (ll& x : row) cin >> x;
    int rank = 0;
    for (int column = 0; column < n; column++) {
        int from = rank;
        while (from < n && a[from][column] == 0) from++;
        if (from == n) continue;
        swap(a[from], a[rank]);
        ll inverse = power(a[rank][column], P - 2);
        for (ll& x : a[rank]) x = x * inverse % P;
        for (int i = 0; i < n; i++) {
            if (i == rank || a[i][column] == 0) continue;
            ll factor = P - a[i][column];
            for (int j = column; j <= n; j++) a[i][j] = (a[i][j] + factor * a[rank][j]) % P;
        }
        rank++;
    }
    for (int i = rank; i < n; i++)
        if (a[i][n]) {
            cout << "NONE\n";
            return 0;
        }
    if (rank < n) {
        cout << "MANY\n";
        return 0;
    }
    for (auto& row : a) cout << row[n] << " ";
    cout << "\n";
}
