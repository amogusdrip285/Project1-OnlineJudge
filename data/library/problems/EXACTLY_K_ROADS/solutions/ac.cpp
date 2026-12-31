#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll FAR = LLONG_MAX / 4;
using Matrix = vector<vector<ll>>;

Matrix join(const Matrix& a, const Matrix& b) {
    int n = b.size();
    Matrix c(a.size(), vector<ll>(n, FAR));
    for (size_t i = 0; i < a.size(); i++)
        for (int k = 0; k < n; k++)
            for (int j = 0; j < n && a[i][k] < FAR; j++) c[i][j] = min(c[i][j], a[i][k] + b[k][j]);
    return c;
}

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    Matrix road(n, vector<ll>(n, FAR)), now(1, vector<ll>(n, FAR));
    while (m--) {
        ll a, b, w;
        cin >> a >> b >> w;
        road[a - 1][b - 1] = min(road[a - 1][b - 1], w);
    }
    now[0][0] = 0;
    for (; k > 0; k /= 2) {
        if (k % 2 == 1) now = join(now, road);
        road = join(road, road);
    }
    cout << (now[0][n - 1] >= FAR ? -1 : now[0][n - 1]) << "\n";
}
