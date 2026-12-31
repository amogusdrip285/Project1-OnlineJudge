#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> sum(n + 1);
    for (int i = 1; i <= n; i++) cin >> sum[i], sum[i] += sum[i - 1];
    vector<vector<ll>> best(n + 1, vector<ll>(n + 1));
    vector<vector<int>> cut(n + 1, vector<int>(n + 1));
    for (int i = 0; i < n; i++) cut[i][i + 1] = i;
    for (int size = 2; size <= n; size++)
        for (int i = 0; i + size <= n; i++) {
            int j = i + size;
            best[i][j] = LLONG_MAX;
            for (int k = max(i + 1, cut[i][j - 1]); k <= min(j - 1, cut[i + 1][j]); k++)
                if (best[i][k] + best[k][j] < best[i][j]) best[i][j] = best[i][k] + best[k][j], cut[i][j] = k;
            best[i][j] += sum[j] - sum[i];
        }
    cout << best[0][n] << "\n";
}
